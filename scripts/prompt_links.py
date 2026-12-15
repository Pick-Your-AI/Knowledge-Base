#!/usr/bin/env python3
"""Offline checks for local Markdown destinations and literal script references.

Scans README.md and prompts/**/*.md by default, including unchanged referrers.
Ordinal duplicate-heading fragments only establish that an anchor exists: reordering
headings can change the intended section. Prefer explicit unique anchors for stable links.
The parser intentionally supports a conservative Markdown subset; unsupported forms are
reported as notes. No URLs are fetched.
"""
import argparse
from dataclasses import dataclass
import html
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit


@dataclass(frozen=True)
class Finding:
    rule: str
    file: str
    line: int
    target: str
    status: str
    repair: str


def inventory(root):
    result = subprocess.run(['git', '-C', str(root), 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                            check=True, stdout=subprocess.PIPE)
    # Deleted tracked files must not continue to resolve.
    return {p for p in result.stdout.decode('utf-8', 'surrogateescape').split('\0')
            if p and (root / p).exists()}


def visible_lines(text, keep_code=False):
    """Mask non-rendered Markdown while retaining line numbers and HTML tags."""
    text = re.sub(r'<!--.*?-->', lambda m: re.sub(r'[^\n]', ' ', m.group()), text, flags=re.S)
    lines, fence = [], None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence):
                fence = None
            lines.append('')
        elif marker:
            fence = marker.group(1)
            lines.append('')
        elif re.match(r'^(?: {4}|\t)', line):
            lines.append('')
        else:
            lines.append(re.sub(r'(`+)(.*?)\1', r'\2' if keep_code else '', line))
    return lines


def slug(text):
    text = html.unescape(re.sub(r'<[^>]*>', '', text)).lower()
    text = re.sub(r'!?\[([^]]*)\]\([^)]*\)', r'\1', text)
    return ''.join('-' if c == ' ' else c for c in text
                   if c in '-_ ' or unicodedata.category(c)[0] not in 'PS')


def anchors(text):
    lines = visible_lines(text, keep_code=True)
    found, used = set(), set()
    for i, line in enumerate(lines):
        for m in re.finditer(r'<([A-Za-z][\w:-]*)\b([^>]*)>', line):
            for a in re.finditer(r'\b(id|name)\s*=\s*(["\'])(.*?)\2', m.group(2), re.I):
                if a.group(1).lower() == 'id' or m.group(1).lower() == 'a':
                    found.add(html.unescape(a.group(3)))
        h = re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$', line)
        heading = h.group(1) if h else None
        if heading is None and i + 1 < len(lines) and line.strip() and re.match(r'^ {0,3}(?:=+|-+)\s*$', lines[i + 1]):
            heading = line.strip()
        if heading is not None:
            base = slug(heading)
            candidate, n = base, 0
            while candidate in used:
                n += 1
                candidate = f'{base}-{n}'
            used.add(candidate)
            found.add(candidate)
    return found


def references(lines):
    definitions = {}
    for line in lines:
        m = re.match(r'^ {0,3}\[([^]]+)\]:\s*(?:<([^>]+)>|(\S+))', line)
        if m:
            definitions.setdefault(' '.join(m.group(1).split()).casefold(), m.group(2) or m.group(3))
    for number, line in enumerate(lines, 1):
        if re.match(r'^ {0,3}\[[^]]+\]:', line):
            continue
        # Do not misdiagnose a complex destination as a broken truncated path.
        complex_link = re.compile(r'!?\[[^]]+\]\([^()\n]*\([^\n]*\)')
        for m in complex_link.finditer(line):
            yield number, 'syntax', m.group()
        line = complex_link.sub(lambda m: ' ' * len(m.group()), line)
        pattern = r'!?\[([^]\n]*)\](?:\((<[^>]*>|[^\s)]*)(?:\s+["\'][^)]*["\'])?\)|\[([^]]*)\])'
        spans = []
        for m in re.finditer(pattern, line):
            spans.append(m.span())
            label, direct, ref = m.groups()
            target = (direct[1:-1] if direct and direct.startswith('<') else direct) if direct is not None else definitions.get(' '.join((ref or label).split()).casefold())
            if target is not None:
                yield number, 'image' if m.group().startswith('!') else 'link', target
        for m in re.finditer(r'!?\[([^]\n]+)\](?![\[(])', line):
            if any(a <= m.start() < b for a, b in spans):
                continue
            target = definitions.get(' '.join(m.group(1).split()).casefold())
            if target is not None:
                yield number, 'image' if m.group().startswith('!') else 'link', target
        for tag in re.finditer(r'<(img|source)\b([^>]*)>', line, re.I):
            for attr in re.finditer(r'\b(src|srcset)\s*=\s*(["\'])(.*?)\2', tag.group(2), re.I):
                for part in attr.group(3).split(',') if attr.group(1).lower() == 'srcset' else [attr.group(3)]:
                    if part.strip():
                        yield number, 'image', part.strip().split()[0]


def scan(root, scope=None):
    root = Path(root).resolve()
    files = inventory(root)
    scope = scope if scope is not None else ('README.md', 'prompts')
    sources = sorted(p for p in files if p.lower().endswith('.md') and any(p == str(s).rstrip('/') or p.startswith(str(s).rstrip('/') + '/') for s in scope))
    findings = []
    def add(rule, file, line, target, status, repair):
        findings.append(Finding(rule, file, line, target, status, repair))
    for source in sources:
        text = (root / source).read_text(encoding='utf-8')
        for line, rule, target in references(visible_lines(text)):
            if rule == 'syntax':
                add(rule, source, line, target, 'unsupported', 'Use a simple destination or review manually.')
                continue
            target = html.unescape(target)
            try:
                url = urlsplit(target)
            except ValueError:
                add(rule, source, line, target, 'unsupported', 'Review malformed destination manually.')
                continue
            if url.scheme or url.netloc or target.startswith('//'):
                add(rule, source, line, target, 'unverified', 'Check external destination separately.')
                continue
            path = unquote(url.path)
            if any(c in path for c in ('\\', '{', '}', '*')):
                add(rule, source, line, target, 'unsupported', 'Use a literal local path or review manually.')
                continue
            dest = posixpath.normpath(posixpath.join('' if path.startswith('/') else posixpath.dirname(source), path.lstrip('/'))) if path else source
            if dest == '..' or dest.startswith('../'):
                add(rule, source, line, target, 'unsupported', 'Keep destinations inside the repository.')
            elif dest not in files and not any(p.startswith(dest.rstrip('/') + '/') for p in files):
                add(rule, source, line, target, 'broken', 'Fix the path and its letter case or restore the target.')
            elif url.fragment:
                if dest not in files or not dest.lower().endswith('.md'):
                    add(rule, source, line, target, 'unverified', 'Check this fragment manually.')
                elif unquote(url.fragment) not in anchors((root / dest).read_text(encoding='utf-8')):
                    add(rule, source, line, target, 'broken', 'Fix the fragment or restore the anchor.')
        # Script literals can occur inside code spans or fenced command examples.
        for number, line in enumerate(text.splitlines(), 1):
            for m in re.finditer(r'(?<![\w./-])(?:[\w.-]+/)*[\w.-]+\.(?:py|sh|js)(?![\w.-])', line):
                target = m.group()
                if '/' in target:
                    matches = [p for p in files if p == target]
                else:
                    matches = [p for p in files if PurePosixPath(p).name == target]
                if len(matches) != 1:
                    add('script', source, number, target, 'unverified', 'Confirm a unique literal script path.')
    return sorted(findings, key=lambda f: (f.file, f.line, f.rule, f.target, f.status))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('scope', nargs='*', help='repository-relative files or directories')
    args = parser.parse_args()
    findings = scan(args.root, args.scope or None)
    for f in findings:
        print(f"{'ERROR' if f.status == 'broken' else 'NOTE'} {f.file}:{f.line}: {f.rule} {f.target}: {f.status}; {f.repair}")
    failed = any(f.status == 'broken' for f in findings)
    print('FAIL' if failed else 'PASS')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
