# Pick Your AI — Education owner tasks

Download: [PDF](Pick-Your-AI-Education-Owner-Tasks.pdf) · [Word](Pick-Your-AI-Education-Owner-Tasks.docx) · [web page](Pick-Your-AI-Education-Owner-Tasks.html) (download and open in a browser)

Four settings only an organization owner can change for the [Education repository](https://github.com/Pick-Your-AI/pick-your-ai-education), plus two follow-ups.

## Status

| Task | Status on December 10, 2026 |
|----|----|
| Turn on secret scanning | Ready to do |
| Turn on private reporting | Ready to do |
| Allow only squash merging | Ready to do |
| Require the automated check | Wait for the team to add it |

## Turn on secret scanning

This warns about leaked keys. Push protection goes further and blocks a key before it lands.

1.  Open [Settings → Advanced Security](https://github.com/Pick-Your-AI/pick-your-ai-education/settings/security_analysis) and scroll to **Secret Protection**.

2.  Select **Enable**, then check that push protection is on too.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/security-2b-secret-protection-dark.png"><img src="images/security-2b-secret-protection.png" alt="Secret Protection setting with its Enable button"></picture>

## Turn on private reporting

This lets people report a vulnerability without posting it publicly.

1.  On the [same page](https://github.com/Pick-Your-AI/pick-your-ai-education/settings/security_analysis), select **Enable** beside **Private vulnerability reporting**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/security-2-settings-dark.png"><img src="images/security-2-settings.png" alt="Private vulnerability reporting setting with its Enable button"></picture>

## Allow only squash merging

Our [maintainer guide](../best-practices/maintainers.md) asks maintainers to squash. This removes the other choices.

1.  Open [Settings → General](https://github.com/Pick-Your-AI/pick-your-ai-education/settings) and scroll to **Pull Requests**.

2.  Untick **Allow merge commits** and **Allow rebase merging**. All three start ticked, as shown here. Each change saves right away.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/owner-1-merge-dark.png"><img src="images/owner-1-merge.png" alt="Merge method settings with all three methods ticked"></picture>

## Require the automated check

Wait until the Education team adds the `validate` check and it runs on every pull request. Requiring it sooner would block merging.

1. Open [Settings → Rules → Rulesets](https://github.com/Pick-Your-AI/pick-your-ai-education/settings/rules) and choose **Review required: default branch**.
2. Tick **Require status checks to pass**, add `validate`, and save.

## Other follow-ups

- **Protect `main`** in the seven public repositories that have no rules yet: [pick-your-ai-market](https://github.com/Pick-Your-AI/pick-your-ai-market/settings/rules), [pick-your-ai-schema](https://github.com/Pick-Your-AI/pick-your-ai-schema/settings/rules), [pick-your-ai-hardware](https://github.com/Pick-Your-AI/pick-your-ai-hardware/settings/rules), [pick-your-ai-data-quality](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/settings/rules), [pick-your-ai-marketing](https://github.com/Pick-Your-AI/pick-your-ai-marketing/settings/rules), [ai-usage-ledger-skill](https://github.com/Pick-Your-AI/ai-usage-ledger-skill/settings/rules) and [universal-asset-discovery](https://github.com/Pick-Your-AI/universal-asset-discovery/settings/rules).
- **Turn on private reporting for the website.** Its security policy sends people there, but it's [turned off](https://github.com/Pick-Your-AI/pick-your-ai-website/settings/security_analysis).

*Settings were read from GitHub on December 10, 2026.*
