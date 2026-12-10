# Pick Your AI — Best practices

Download: [PDF](Pick-Your-AI-Best-Practices.pdf) · [Word](Pick-Your-AI-Best-Practices.docx) · [web page](Pick-Your-AI-Best-Practices.html) (download and open in a browser)

How we work together on GitHub, from your first issue to a merged change.

1.  **Issue:** Agree on the work
2.  **Branch or fork:** Team members branch, everyone else forks
3.  **Pull request:** Propose the change
4.  **One approval:** From someone other than the author
5.  **Squash merge:** One commit, easy to undo

## Start here

These practices apply across Pick Your AI’s repositories. If a repository’s own `CONTRIBUTING.md` says something different, follow that.

| You are | What you can do | Start with |
|----|----|----|
| New here | Fork, open issues, suggest changes | [Joining](#joining) |
| Team member | Push branches, review and approve | [Branches](#branches-and-forks) |
| Maintainer or lead | Merge, triage, welcome people | [Reviews](#reviews-and-merging) |

Screenshots use the [Education repository](https://github.com/Pick-Your-AI/pick-your-ai-education) as the example, from an owner’s account. You may see fewer buttons.

## Joining

*For everyone*

1.  Join our Discord.
2.  Run `/join-org` and sign in to GitHub. An owner reviews your request.
3.  Accept the GitHub invitation.
4.  Choose “Ask to join a team”. That team’s leads and maintainers vote.

You don’t need to join to contribute. Anyone can fork a public repository and open a pull request. Everyone follows the [Code of Conduct](https://github.com/Pick-Your-AI/.github/blob/main/CODE_OF_CONDUCT.md).

## Notifications

*For everyone*

On the repositories you work in, choose Watch → Custom and tick issues, pull requests, discussions and security alerts. Everywhere else, use “Participating and @mentions”.

To keep real problems visible:

1.  In your GitHub notification settings, unwatch repositories you don’t follow and set Actions to failed workflows only.
2.  Save inbox filters for `reason:security-alert`, `reason:review-requested` and `reason:mention`. Read them in that order.
3.  Mute a thread once your part is done. Check everything else once a week.

### Step by step

1.  On the repository page, open **Watch** and choose **Custom**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/notif-1-watch-dark.png"><img src="images/notif-1-watch.png" alt="Watch menu open with Custom ringed"></picture>

2.  Tick Issues, Pull requests, Discussions and Security alerts, then select **Apply**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/notif-2-custom-dark.png"><img src="images/notif-2-custom.png" alt="Custom events dialog with four boxes ticked"></picture>

3.  In your [notification settings](https://github.com/settings/notifications), open **View watched repositories** and unwatch what you don’t follow.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/notif-3-settings-dark.png"><img src="images/notif-3-settings.png" alt="Subscriptions settings with View watched repositories ringed"></picture>

4.  On the same page, open **Actions**. Tick **On GitHub** and **Only notify for failed workflows**, then select **Save**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/notif-4-actions-dark.png"><img src="images/notif-4-actions.png" alt="Actions notification options"></picture>

5.  In your [inbox](https://github.com/notifications), select **Add new filter**, then **Create new filter**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/notif-5-filter-dark.png"><img src="images/notif-5-filter.png" alt="Filters dialog with Create new filter ringed"></picture>

## Branches and forks

*For everyone*

- **If you have write access:** push a branch named `contrib/<your-login>/<topic>` and open a pull request. No fork needed.
- **If you don’t:** fork, push to the fork, and open the pull request from there.
- **Keep it small:** one change per pull request, linked to its issue.

### Step by step

1.  **With write access:** open the **main** menu, type your branch name, and select **Create branch**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/branch-1-create-dark.png"><img src="images/branch-1-create.png" alt="Branch menu with a new contrib branch name typed"></picture>

2.  **Without it:** select **Fork**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/branch-2-fork-dark.png"><img src="images/branch-2-fork.png" alt="Repository header with Fork ringed"></picture>

3.  Choose your own account as the owner, then select **Create fork**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/branch-3-fork-form-dark.png"><img src="images/branch-3-fork-form.png" alt="Create a new fork form"></picture>

4.  **Both:** when your change is ready, go to Pull requests and select **New pull request**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/branch-4-pr-dark.png"><img src="images/branch-4-pr.png" alt="Pull requests page with New pull request ringed"></picture>

## Commits and titles

*For everyone*

You don’t need conventional or signed commits unless a repository asks for them. Make the pull request title a clear instruction, such as “Add a beginner lesson on prompts”. With squash merging, it becomes the history.

### Where to find it

- Before merging, select the pencil beside the pull request title, rewrite it, and select **Save**.

  <picture><source media="(prefers-color-scheme: dark)" srcset="images/commit-1-title-dark.png"><img src="images/commit-1-title.png" alt="Pull request title being edited"></picture>

## Where to talk

*For everyone*

| Where         | Use it for                                               |
|---------------|----------------------------------------------------------|
| Issues        | Work with a clear finish: a task, mistake or decision    |
| Discussions   | Open questions and ideas, where a repository has them on |
| Pull requests | Feedback on that specific change                         |
| Discord       | Quick chat and coordination                              |

If a repository has no Discussions tab, ask in an issue. Move any decision made in Discord into an issue so others can find it.

### Step by step

1.  Open **Discussions** and select **New discussion**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/comm-1-discussions-dark.png"><img src="images/comm-1-discussions.png" alt="Discussions tab with New discussion ringed"></picture>

2.  Pick a category. Use **Q&A** for questions, so one reply can be marked as the answer.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/comm-2-category-dark.png"><img src="images/comm-2-category.png" alt="Discussion category list"></picture>

## Security

*For everyone*

- **Found a vulnerability?** Don’t post it publicly. Use Security → Report a vulnerability if the repository offers it, or message an organization owner privately. See the [security policy](https://github.com/Pick-Your-AI/.github/blob/main/SECURITY.md).
- **Leaked a key?** Revoke it first, then tell an owner. Deleting the commit isn’t enough.
- **Use your own account.** Never share keys or tokens, or paste them into issues, pull requests or logs.

## Protection and access

*For maintainers and leads*

Protect `main` in every repository: require a pull request and one approval, and block deletion and force-pushes. Add required checks once they run reliably. Ask an owner to set these up.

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

## Reviews and merging

*For maintainers and leads*

- **Approvals:** one, from someone with write access who isn’t the author. A new push needs a fresh approval from someone other than the person who pushed.
- **Who merges:** maintainers and leads.
- **Merge method:** squash, so each pull request becomes one commit that is easy to undo. GitHub may offer “Create a merge commit” first, so switch it.
- **If merging is blocked** by a branch restriction, maintainers can choose the bypass option. It never replaces the approval or required checks.
- **Pullfrog:** its AI reviews are advice. They don’t replace a person’s approval.

### Step by step

1.  Open the pull request’s **Files changed** tab, read the changes, and select **Submit review**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/review-1-files-dark.png"><img src="images/review-1-files.png" alt="Files changed tab with Submit review ringed"></picture>

2.  Choose **Approve** or **Request changes**, then select **Submit review**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/review-2-approve-dark.png"><img src="images/review-2-approve.png" alt="Review panel with Approve ringed"></picture>

3.  Once approved, open the arrow beside the merge button and choose **Squash and merge**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/review-3-squash-dark.png"><img src="images/review-3-squash.png" alt="Merge method menu with Squash and merge ringed"></picture>

## Issue triage

*For maintainers and leads*

- **Issue types** say what it is: Task, Bug, Feature, Epic, Documentation and so on.
- **Labels** say anything else useful, such as `good first issue` or `help wanted`.
- **Milestones** are for dated goals.
- **Project boards** hold status and priority. Find yours in the [project list](https://github.com/orgs/Pick-Your-AI/projects).
- **Templates:** add one for each common request, such as a bug or a correction.
- **Stale bot:** skip it. It closes valid long-running work. Review old issues monthly, and close unanswered questions after 30 days with a note.

### Step by step

1.  Open an issue. The sidebar holds its assignee, labels, type, project and milestone.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-1-sidebar-dark.png"><img src="images/triage-1-sidebar.png" alt="Issue with its sidebar"></picture>

2.  Select **Labels** and tick the ones that fit. Your choice saves when the menu closes.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-2-labels-dark.png"><img src="images/triage-2-labels.png" alt="Labels picker open"></picture>

3.  For a dated goal, go to Issues → Milestones and select **New milestone**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-3-milestones-dark.png"><img src="images/triage-3-milestones.png" alt="Milestones page with New milestone ringed"></picture>

4.  On the project board, use the **Kanban** tab to see status. This view is filtered to one repository; don’t select **Save**, which changes it for everyone.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-4-board-dark.png"><img src="images/triage-4-board.png" alt="Education board in Kanban view"></picture>

## Welcoming contributors

*For maintainers and leads*

- **CONTRIBUTING.md:** repositories without one show the [organization’s version](https://github.com/Pick-Your-AI/.github/blob/main/CONTRIBUTING.md). Add a short local one covering what to work on, which checks to run, and who reviews.
- **First tasks:** keep a few small `good first issue` tasks open.
- **DCO or CLA:** neither. Our public repositories are MIT-licensed, and GitHub’s terms put contributions under that same license.
- **Joining:** point people to Discord. Please don’t invite them by hand.

Aim to reply within two days. A welcome you can paste:

> Thanks for your first contribution! I’ll review this within two days. If anything here is unclear, ask in this thread or in our Discord.

### Step by step

1.  On the repository page, open the **+** menu and choose **Create new file**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/onboard-1-addfile-dark.png"><img src="images/onboard-1-addfile.png" alt="Add file menu with Create new file ringed"></picture>

2.  Name it `CONTRIBUTING.md`, write the guide, and select **Commit changes…**. Save it to a new branch and open a pull request.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/onboard-2-contributing-dark.png"><img src="images/onboard-2-contributing.png" alt="New file editor named CONTRIBUTING.md"></picture>

## CI and untrusted code

*For maintainers and leads*

Give each repository one main check that covers its tests and formatting. Require it once it runs on every pull request; a required check that gets skipped blocks merging.

For pull requests from forks:

- Use the `pull_request` trigger. GitHub then withholds secrets and gives the job a read-only token.
- Don’t use `pull_request_target` to run a contributor’s code. It can expose secrets.
- First-time contributors already need approval before workflows run. Before approving, read any changes to `.github/workflows`, scripts and dependencies.
- Branches inside the repository can reach its secrets. Keep deployment secrets in an environment limited to `main`.

### Step by step

1.  Open **Actions** and select **New workflow** to add a check.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/ci-1-actions-dark.png"><img src="images/ci-1-actions.png" alt="Actions tab with New workflow ringed"></picture>

2.  On a pull request, open **Checks** to see the results.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/ci-2-checks-dark.png"><img src="images/ci-2-checks.png" alt="Checks tab of a pull request"></picture>

## Releases

*For maintainers and leads*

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

## Moderation

*For maintainers and leads*

1.  **Spam:** hide the comment, report it to GitHub, and ask an organization owner to block the account.
2.  **Heated thread:** post one calm reminder of the Code of Conduct. If it continues, lock the thread from its sidebar and give the reason.
3.  **Ignoring guidelines:** point to the specific rule and say what needs to change. If it happens again, close the pull request with a reason.
4.  **Harassment or threats:** skip these steps and tell an organization owner privately.

If you’re part of the dispute, ask another lead to handle it.

Last checked against GitHub on December 10, 2026. Merge method, triage and reply-time advice are recommendations.

### Step by step

1.  To hide or report a comment, open its **…** menu.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-1-hide-dark.png"><img src="images/mod-1-hide.png" alt="Comment menu showing Hide and Report content"></picture>

2.  To lock a thread, select **Lock conversation** at the bottom of the sidebar.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-2-lock-dark.png"><img src="images/mod-2-lock.png" alt="Sidebar with Lock conversation ringed"></picture>

3.  Choose a reason, then select **Lock conversation**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-3-lock-dialog-dark.png"><img src="images/mod-3-lock-dialog.png" alt="Lock dialog with the list of reasons"></picture>

------------------------------------------------------------------------

Pick Your AI is a volunteer project that is being set up as a non-profit. [pickyour.ai](https://pickyour.ai)
