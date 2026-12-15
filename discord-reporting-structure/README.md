# Pick Your AI — Discord reporting structure

Download: [PDF](Pick-Your-AI-Discord-Reporting-Structure.pdf) · [Word](Pick-Your-AI-Discord-Reporting-Structure.docx) · [web page](Pick-Your-AI-Discord-Reporting-Structure.html) (download and open in a browser)

Who gets told when a team member hasn't joined our Discord yet.

## The rule

Missing people are reported up, never down. When someone is on a GitHub team but their Discord account isn't connected, the bot lists them in a pinned post. A missing lead or maintainer is listed only where the person they report to can see it.

```mermaid
%% alt: Flowchart of where missing people are listed: team members in their team channel, maintainers in their leads channel, leads in the owners' channel
flowchart TD
  T["Missing team member"] --> TC["Their team's channel"]
  M["Missing maintainer"] --> LC["Their leads' channel"]
  L["Missing lead"] --> OD["#35;owners-desk"]
```

| Who is missing | Where they're listed | Who follows up |
|----|----|----|
| Team member | Their team's channel | The team |
| Maintainer | Their leads' channel, such as `#android-leads` | That team's leads |
| Lead, for a project or an area | `#owners-desk` | Organization owners |
| Review lead | `#owners-desk` | Organization owners |

## Example: Research

| Who is missing | Where they're listed |
|----|----|
| Market Intel team member | `#market-intel` |
| Research maintainer | `#research-leads` |
| Market Intel lead | `#owners-desk` |
| Research lead | `#owners-desk` |

## The details

- **More than one role:** someone who is both a maintainer and a lead is listed only as a lead.
- **No leads above:** if a maintainer's team has no leads, the next leads up are told. If there are none, the owners are.
- **Owners** are never listed.
- **Nobody missing:** the channel has no pinned post.
- **Organization Maintainers** is a GitHub access group, not a rank, so it has no list.

Posts show GitHub usernames, never Discord names, and don't notify anyone.

## If you're listed

Run `/join-org` in our Discord and sign in with GitHub. The post updates by itself once your accounts are linked. See the [team access flow](../discord-team-access-flow/README.md).

*Based on the bot's code as of December 10, 2026.*
