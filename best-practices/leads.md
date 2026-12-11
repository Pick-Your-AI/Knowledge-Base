# Pick Your AI — Lead guide

Guides: [Everyone](README.md) · [Maintainers](maintainers.md) · **Leads**

Download: [PDF](Pick-Your-AI-Lead-Guide.pdf) · [Word](Pick-Your-AI-Lead-Guide.docx) · [web page](Pick-Your-AI-Lead-Guide.html) (download and open in a browser)

Set direction, build your team, and take what maintainers pass up.

1.  **Plan:** Set dated goals
2.  **Staff:** Vote on who joins
3.  **Set up:** Make contributing easy
4.  **Release:** Publish when needed
5.  **Resolve:** Settle disputes

## Start here

This builds on [Best practices](README.md) and the [Maintainer guide](maintainers.md). As a lead, you set direction, build the team, and take what maintainers pass up.

| You handle                       | Take to an owner                   |
|----------------------------------|------------------------------------|
| Milestones and the project board | Branch rules and security settings |
| Votes on who joins               | Changing a team’s access           |
| Repository setup and releases    | Blocking an account                |
| Repeat problems and disputes     | Harassment or threats              |

Screenshots use the [Education repository](https://github.com/Pick-Your-AI/pick-your-ai-education) as the example, from an owner’s account. You may see fewer buttons.

## Planning

- **Milestones** are for dated goals.
- **Project boards** hold status and priority. Find yours in the [project list](https://github.com/orgs/Pick-Your-AI/projects).
- **Stale bot:** skip it. It closes valid long-running work.

### Step by step

1.  For a dated goal, go to Issues → Milestones and select **New milestone**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-3-milestones-dark.png"><img src="images/triage-3-milestones.png" alt="Milestones page with New milestone ringed"></picture>

2.  On the project board, use the **Kanban** tab to see status. This view is filtered to one repository; don’t select **Save**, which changes it for everyone.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-4-board-dark.png"><img src="images/triage-4-board.png" alt="Education board in Kanban view"></picture>

## Your team

### Who joins

When someone asks to join, a vote card appears in your leads channel on Discord. Leads and maintainers vote, and more than half must agree. Every vote needs a reason. After three days without a result, it goes to the owners.

Please don’t invite people by hand.

### Who can do what

Give access through teams, never to individuals:

| Access | Who gets it | What it allows |
|----|----|----|
| Read | Every organization member | View, fork, comment |
| Triage | Teams under Organization Maintainers | Label, assign and close issues |
| Write | A repository’s own team | Push branches, approve pull requests |
| Maintain | Its leads and maintainers | Merge, run the repository day to day |
| Admin | Organization owner | Change rules, security and access |

### Where to find it

- To see what a team can do, open the team’s **Repositories** tab and check its role.

  <picture><source media="(prefers-color-scheme: dark)" srcset="images/access-1-team-dark.png"><img src="images/access-1-team.png" alt="Education lead team with the Maintain role ringed"></picture>

## Setting up a repository

### Protect the main branch

Protect `main` in every repository: require a pull request and one approval, and block deletion and force-pushes. Add required checks once they run reliably. Ask an owner to set these up.

### Help people contribute

- **CONTRIBUTING.md:** repositories without one show the [organization’s version](https://github.com/Pick-Your-AI/.github/blob/main/CONTRIBUTING.md). Add a short local one covering what to work on, which checks to run, and who reviews.
- **Issue templates:** add one for each common request, such as a bug or a correction.
- **DCO or CLA:** neither. Our public repositories are MIT-licensed, and GitHub’s terms put contributions under that same license.

### Step by step

1.  On the repository page, open the **+** menu and choose **Create new file**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/onboard-1-addfile-dark.png"><img src="images/onboard-1-addfile.png" alt="Add file menu with Create new file ringed"></picture>

2.  Name it `CONTRIBUTING.md`, write the guide, and select **Commit changes…**. Save it to a new branch and open a pull request.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/onboard-2-contributing-dark.png"><img src="images/onboard-2-contributing.png" alt="New file editor named CONTRIBUTING.md"></picture>

## Automated checks

Give each repository one main check that covers its tests and formatting. Ask an owner to require it once it runs on every pull request; a required check that gets skipped blocks merging.

- Use the `pull_request` trigger. For forks, GitHub then withholds secrets and gives the job a read-only token.
- Don’t use `pull_request_target` to run a contributor’s code. It can expose secrets.
- Branches inside the repository can reach its secrets. Keep deployment secrets in an environment limited to `main`.

### Where to find it

- Open **Actions** and select **New workflow** to add a check.

  <picture><source media="(prefers-color-scheme: dark)" srcset="images/ci-1-actions-dark.png"><img src="images/ci-1-actions.png" alt="Actions tab with New workflow ringed"></picture>

## Releases

Skip releases until someone depends on a fixed version. Then:

- **Tag** as `v1.2.3`: the first number for breaking changes, the second for additions, the third for fixes.
- **Notes:** use GitHub’s “Generate release notes”, then add a plain summary at the top.
- **Changelog:** keep a `CHANGELOG.md` only if others build on the files.

### Step by step

1.  Open **Releases** and select **Create a new release**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/release-1-releases-dark.png"><img src="images/release-1-releases.png" alt="Releases page with Create a new release ringed"></picture>

2.  Choose a tag, then select **Generate release notes**. The button works once a tag is chosen.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/release-2-form-dark.png"><img src="images/release-2-form.png" alt="New release form with the tag picker ringed"></picture>

3.  A finished release looks like this one from the brand kit.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/release-3-example-dark.png"><img src="images/release-3-example.png" alt="Published brand kit release"></picture>

## Escalated moderation

Maintainers handle the first response. You step in when it isn’t enough:

1.  **It keeps happening:** message the person privately, name the rule, and say what happens next. If it continues, close the pull request with a reason.
2.  **Someone needs blocking:** send an owner the links and what has been tried. Only owners can block people from the organization.
3.  **Maintainers disagree:** hear each side, decide, and write the decision in the issue.
4.  **Harassment or threats:** tell an owner privately right away. Don’t investigate it in public.

If you’re part of the dispute, hand it to another lead or an owner. The [Code of Conduct](https://github.com/Pick-Your-AI/.github/blob/main/CODE_OF_CONDUCT.md) is the standard for every decision.

Last checked against GitHub on December 10, 2026. Planning, setup and moderation steps are recommendations.

------------------------------------------------------------------------

Pick Your AI is a volunteer project that is being set up as a non-profit. [pickyour.ai](https://pickyour.ai)
