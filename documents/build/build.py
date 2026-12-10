"""Build the branded copies: Markdown, web page, PDF and Word.

Usage: python3 documents/build/build.py CLONES [group ...]
CLONES holds a checkout of each source repository. Needs pandoc and chromium.
"""
import base64,concurrent.futures,datetime,html,pathlib,posixpath,re,subprocess,sys,tempfile,zipfile
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; OUT=H.parent
sys.path.insert(0,str(H))
from manifest import DOCS
CL=pathlib.Path(sys.argv[1]).resolve(); only=sys.argv[2:]
TMP=pathlib.Path(tempfile.mkdtemp())
REPOS={p.name for p in CL.iterdir()}|{'internal-discussion','meeting-transcriptions-pipeline'}
GH='https://github.com/Pick-Your-AI/'
def sh(*a,**k): return subprocess.run(a,check=True,capture_output=True,text=True,**k).stdout
def uri(p,m): return f'data:{m};base64,'+base64.b64encode(p.read_bytes()).decode()
B=H/'brand'
fonts=''.join(x for x in re.findall(r'@font-face \{.*?\}\n',(B/'fonts.css').read_text(),re.S) if 'plex-mono' not in x)
fonts=re.sub(r'url\("([^"]+)"\)',lambda m:f'url("{uri(B/m[1],"font/woff2")}")',fonts)
TOKENS=(B/'tokens.css').read_text(); CSS=(H/'page.css').read_text(); PRINT=(H/'print.css').read_text()
LOGO=uri(B/'lockup-horizontal-on-dark.svg','image/svg+xml'); ICON=uri(B/'favicon.svg','image/svg+xml')
JS=(H/'page.js').read_text()
def refdoc():
    raw=subprocess.run(['pandoc','--print-default-data-file','reference.docx'],check=True,capture_output=True).stdout
    (TMP/'r0').write_bytes(raw); zi=zipfile.ZipFile(TMP/'r0'); zo=zipfile.ZipFile(TMP/'ref.docx','w',zipfile.ZIP_DEFLATED)
    for i in zi.infolist():
        d=zi.read(i)
        if i.filename=='word/styles.xml':
            x=re.sub(r'<w:rFonts [^>]*/>','<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial" w:eastAsia="Arial"/>',d.decode())
            def st(m):
                s=m[0]; c='13775E' if 'w:styleId="Hyperlink"' in s else '12302E'
                s=re.sub(r'<w:color [^>]*/>',f'<w:color w:val="{c}"/>',s)
                if re.search(r'w:styleId="Heading\d"',s): s=re.sub(r'(<w:rPr>\s*(?:<w:rFonts[^>]*/>)?)',r'\1<w:b/>',s,1)
                return s
            d=re.sub(r'<w:style .*?</w:style>',st,x,flags=re.S).encode()
        zo.writestr(i,d)
    zo.close()
def widen(path):
    """Make Word tables use the full page width."""
    p=pathlib.Path(path); tmp=p.with_suffix('.tmp'); zi=zipfile.ZipFile(p); zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
    for i in zi.infolist():
        d=zi.read(i)
        if i.filename=='word/document.xml': d=re.sub(rb'<w:tblW [^>]*/>',b'<w:tblW w:type="pct" w:w="5000"/>',d)
        zo.writestr(i,d)
    zo.close(); tmp.replace(p)
def absolute(url,repo,path,img=False):
    if re.match(r'^(https?:|mailto:|#|data:)',url): return url
    u,_,frag=url.partition('#'); t=posixpath.normpath(posixpath.join(posixpath.dirname(path),u)) if not u.startswith('/') else u[1:]
    first=t.split('/')[0]
    while first=='..': t=t[3:]; first=t.split('/')[0]
    if first in REPOS and not (CL/repo/first).exists(): repo,t=first,t[len(first)+1:]
    kind='raw' if img else ('tree' if (CL/repo/t).is_dir() else 'blob')
    return GH+f'{repo}/{kind}/main/{t}'+('#'+frag if frag else '')
def one(doc):
    group,name,title,repo,path=doc; src=CL/repo/path
    t=src.read_text(); sha=sh('git','-C',str(CL/repo),'log','-1','--format=%h','--',path).strip()
    t=re.sub(r'^---\n.*?\n---\n','',t,flags=re.S) if t.startswith('---\n') else t
    fences=re.split(r'(^```.*?^```[^\n]*$|^~~~.*?^~~~[^\n]*$)',t,flags=re.S|re.M)
    for i in range(0,len(fences),2):
        s=re.sub(r'<!--.*?-->','',fences[i],flags=re.S); s=re.sub(r'<script.*?</script>','',s,flags=re.S|re.I)
        s=re.sub(r'(!?)(\[[^\]\n]*\])\(([^)\s]+)((?:\s+"[^"]*")?)\)',lambda m:f'{m[1]}{m[2]}({absolute(m[3].strip("<>"),repo,path,bool(m[1]))}{m[4]})',s)
        s=re.sub(r'^(\[[^\]\n]+\]:\s*)(\S+)',lambda m:m[1]+absolute(m[2],repo,path),s,flags=re.M)
        fences[i]=s
    t=''.join(fences).strip()+'\n'
    h=re.match(r'\s*#\s+(.+?)\s*#*\n',t)
    if h: t=t[h.end():]
    title=title or (re.sub(r'[`*]','',h[1]) if h else name.replace('-',' ').capitalize())
    d=OUT/group/name; d.mkdir(parents=True,exist_ok=True); fn='Pick-Your-AI-'+'-'.join(w[:1].upper()+w[1:] for w in re.sub(r'[^\w -]','',title).replace('-',' ').split()); base=d/fn; url=f'{GH}{repo}/blob/main/{path}'
    note=f'Copy of [{path}]({url}) in `{repo}`, version `{sha}`. The original is the official version.'
    bits=' · '.join(f'[{l}]({fn}.{e})' for l,e in (('PDF','pdf'),('Word','docx'),('web page','html')))
    (d/'README.md').write_text(f'# {title}\n\nDownload: {bits} (download and open in a browser)\n\n{t}\n---\n\n{note}\n')
    f=TMP/(group.replace('/','_')+'_'+name); f.with_suffix('.md').write_text(t)
    body=sh('pandoc','-f','gfm','-t','html5','--wrap=none','--syntax-highlighting=none',str(f.with_suffix('.md')))
    body=re.sub(r'<(/?)h1\b',r'<\1h2',body)
    body=re.sub(r'<table.*?</table>',lambda m:'<div class="scroll">'+m[0]+'</div>',body,flags=re.S)
    e=html.escape
    foot=f'<footer><div class="wrap"><p>Copy of <a href="{url}">{e(path)}</a> in {e(repo)}, version <code>{sha}</code>. The original is the official version.</p><p>Pick Your AI is a volunteer project that is being set up as a non-profit. <a href="https://pickyour.ai">pickyour.ai</a></p></div></footer>'
    def page(extra='',js='',theme='',switch=''):
        return f'<!DOCTYPE html>\n<html lang="en"{theme}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pick Your AI — {e(title)}</title><link rel="icon" href="{ICON}"><style>{TOKENS}</style><style>{fonts}</style><style>{CSS}{extra}</style></head><body><header data-theme="dark"><div class="wrap"><div class="bar"><img src="{LOGO}" alt="Pick Your AI" width="163" height="36">{switch}</div><h1>{e(title)}</h1></div></header><div class="wrap cols"><nav aria-label="Sections"><ul></ul></nav><main>{body}</main></div>{foot}{js}</body></html>\n'
    base.with_suffix('.html').write_text(page(js=f'<script>{JS}</script>',switch='<button id="theme" type="button">Dark mode</button>'))
    p=f.with_suffix('.html'); p.write_text(page(extra=PRINT.replace('TITLE',title.replace('"',"'")),theme=' data-theme="light"'))
    sh('chromium','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer',f'--user-data-dir={f}-chrome','--virtual-time-budget=5000',f'--print-to-pdf={base}.pdf',f'file://{p}')
    w=f.with_suffix('.docx.md'); w.write_text(f'![Pick Your AI](lockup-horizontal-on-light-256.png){{width=1.9in}}\n\n# {title}\n\n{t}\n\n---\n\n{note}\n')
    sh('pandoc','-f','gfm+attributes','-t','docx','--syntax-highlighting=none',f'--reference-doc={TMP}/ref.docx',f'--resource-path={B}','-o',f'{base}.docx',str(w))
    widen(f'{base}.docx')
    return group,name,title,repo,path,fn
def main():
    refdoc(); todo=[d for d in DOCS if not only or any(d[0].startswith(o) for o in only)]
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        fs={ex.submit(one,d):d for d in todo}; done={}; bad=[]
        for f in concurrent.futures.as_completed(fs):
            try: r=f.result(); done[(r[0],r[1])]=r
            except Exception as x: bad.append(fs[f]); print('FAILED',fs[f],getattr(x,'stderr',x))
    if not only:
        out=['# Documents','','Branded copies of Pick Your AI\'s standard documents. Each original stays in its own repository and is the official version.','']
        last=None
        for d in DOCS:
            r=done.get((d[0],d[1]))
            if not r: continue
            if r[0]!=last:
                last=r[0]; g=last.replace('templates/','Templates: ').replace('-',' '); g=g[0].upper()+g[1:]
                out+=['',f'## {g}','','| Document | Formats | Original |','| --- | --- | --- |']
            b=f'{r[0]}/{r[1]}/{r[5]}'; out.append(f'| {r[2]} | [Read]({r[0]}/{r[1]}/README.md) · [PDF]({b}.pdf) · [Word]({b}.docx) · [Web page]({b}.html) | [{r[3]}]({GH}{r[3]}/blob/main/{r[4]}) |')
        out+=['','To rebuild after an original changes, see [build](build/README.md).','']
        (OUT/'README.md').write_text(re.sub(r'\n{3,}','\n\n','\n'.join(out)))
    print(len(done),'built',len(bad),'failed')
main()
