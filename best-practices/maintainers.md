# Pick Your AI — Maintainer guide

Guides: [Everyone](README.md) · **Maintainers** · [Leads](leads.md)

Download: [PDF](Pick-Your-AI-Maintainer-Guide.pdf) · [Word](Pick-Your-AI-Maintainer-Guide.docx) · [web page](Pick-Your-AI-Maintainer-Guide.html) (download and open in a browser)

Review, merge, triage and keep conversations healthy.

1.  **Sort:** Label new issues
2.  **Review:** Read the changes
3.  **Check:** Make sure checks pass
4.  **Merge:** Squash into one commit
5.  **Reply:** Aim for two days

## Start here

This builds on [Best practices](README.md), so read that first. As a maintainer, you keep one repository moving each day.

| You handle              | Take to a lead                |
|-------------------------|-------------------------------|
| Sorting issues          | Deadlines and priorities      |
| Reviewing and merging   | Changes to who has access     |
| Welcoming contributors  | Repository setup and releases |
| Spam and heated threads | Repeat problems and disputes  |

Screenshots use the [Education repository](https://github.com/Pick-Your-AI/pick-your-ai-education) as the example, from an owner’s account. You may see fewer buttons.

## Issue triage

- **Issue types** say what it is: Task, Bug, Feature, Epic, Documentation and so on.
- **Labels** say anything else useful, such as `good first issue` or `help wanted`.
- **Old issues:** review them monthly, and close unanswered questions after 30 days with a note.

### Step by step

1.  Open an issue. The sidebar holds its assignee, labels, type, project and milestone.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-1-sidebar-dark.png"><img src="images/triage-1-sidebar.png" alt="Issue with its sidebar"></picture>

2.  Select **Labels** and tick the ones that fit. Your choice saves when the menu closes.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/triage-2-labels-dark.png"><img src="images/triage-2-labels.png" alt="Labels picker open"></picture>

## Reviews and merging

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

## Checks and forks

Read the check results before you merge. Take extra care with pull requests from forks:

- First-time contributors need your approval before workflows run. Before approving, read any changes to `.github/workflows`, scripts and dependencies.
- If a change uses `pull_request_target`, ask a lead before merging. It can expose secrets.

### Where to find it

- On a pull request, open **Checks** to see the results.

  <picture><source media="(prefers-color-scheme: dark)" srcset="images/ci-2-checks-dark.png"><img src="images/ci-2-checks.png" alt="Checks tab of a pull request"></picture>

## Welcoming contributors

- Aim to reply within two days.
- Keep a few small `good first issue` tasks open.
- If someone wants to join, point them to Discord. Please don’t invite them by hand.
- Vote on join requests for your team when they appear in its leads channel on Discord.

A welcome you can paste:

> Thanks for your first contribution! I’ll review this within two days. If anything here is unclear, ask in this thread or in our Discord.

## Day-to-day moderation

1.  **Spam:** hide the comment and report it to GitHub. Ask a lead to get the account blocked.
2.  **Heated thread:** post one calm reminder of the [Code of Conduct](https://github.com/Pick-Your-AI/.github/blob/main/CODE_OF_CONDUCT.md). If it continues, lock the thread and give the reason.
3.  **Ignoring guidelines:** point to the specific rule and say what needs to change. If it happens again, tell a lead.
4.  **Harassment or threats:** skip these steps and tell an organization owner privately.

If you’re part of the dispute, ask someone else to handle it. Leads pick up the rest in the [Lead guide](leads.md).

### Step by step

1.  To hide or report a comment, open its **…** menu.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-1-hide-dark.png"><img src="images/mod-1-hide.png" alt="Comment menu showing Hide and Report content"></picture>

2.  To lock a thread, select **Lock conversation** at the bottom of the sidebar.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-2-lock-dark.png"><img src="images/mod-2-lock.png" alt="Sidebar with Lock conversation ringed"></picture>

3.  Choose a reason, then select **Lock conversation**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/mod-3-lock-dialog-dark.png"><img src="images/mod-3-lock-dialog.png" alt="Lock dialog with the list of reasons"></picture>

Last checked against GitHub on December 10, 2026. Squash merging, triage and reply times are recommendations.

------------------------------------------------------------------------

Pick Your AI is a volunteer project that is being set up as a non-profit. [pickyour.ai](https://pickyour.ai)
