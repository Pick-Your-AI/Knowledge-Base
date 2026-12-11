# Pick Your AI — Best practices

Guides: **Everyone** · [Maintainers](maintainers.md) · [Leads](leads.md)

Download: [PDF](Pick-Your-AI-Best-Practices.pdf) · [Word](Pick-Your-AI-Best-Practices.docx) · [web page](Pick-Your-AI-Best-Practices.html) (download and open in a browser)

How we work together on GitHub, from your first issue to a merged change.

1.  **Issue:** Agree on the work
2.  **Branch or fork:** Team members branch, everyone else forks
3.  **Pull request:** Propose the change
4.  **One approval:** From someone other than the author
5.  **Squash merge:** One commit, easy to undo

## Start here

These practices apply across Pick Your AI’s repositories. If a repository’s own `CONTRIBUTING.md` says something different, follow that.

| You are     | Read                                                     |
|-------------|----------------------------------------------------------|
| New here    | This page, starting with [Joining](#joining)             |
| Team member | This page, starting with [Branches and forks](#branches-and-forks) |
| Maintainer  | This page, then the [Maintainer guide](maintainers.md)   |
| Lead        | Both, then the [Lead guide](leads.md)                    |

Screenshots use the [Education repository](https://github.com/Pick-Your-AI/pick-your-ai-education) as the example, from an owner’s account. You may see fewer buttons.

## Joining

1.  Join our Discord.
2.  Run `/join-org` and sign in to GitHub. An owner reviews your request.
3.  Accept the GitHub invitation.
4.  Choose “Ask to join a team”. That team’s leads and maintainers vote.

You don’t need to join to contribute. Anyone can fork a public repository and open a pull request. Everyone follows the [Code of Conduct](https://github.com/Pick-Your-AI/.github/blob/main/CODE_OF_CONDUCT.md).

## Notifications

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

You don’t need conventional commits unless a repository asks for them. Signing is optional for now; [here’s how to get ready](#signing-your-commits). Make the pull request title a clear instruction, such as “Add a beginner lesson on prompts”. With squash merging, it becomes the history.

### Where to find it

- Before merging, select the pencil beside the pull request title, rewrite it, and select **Save**.

  <picture><source media="(prefers-color-scheme: dark)" srcset="images/commit-1-title-dark.png"><img src="images/commit-1-title.png" alt="Pull request title being edited"></picture>

## Signing your commits

> **Not required yet.** We plan to require signed commits later, but there’s no date. If you set this up now, your work won’t get stuck when we do.

Signing proves a commit really came from you. GitHub shows a **Verified** badge beside it. Setup takes a few minutes, once per computer.

**Only edit files on GitHub’s website?** You’re done. GitHub signs those commits for you.

### Step by step

1.  Open Terminal on Mac or Linux, or Git Bash on Windows. Check that Git is version 2.34 or newer:

    ``` bash
    git --version
    ```

2.  Make a signing key. If it asks to overwrite a file, type `n`, because you already have one. A passphrase is optional, but safer.

    ``` bash
    mkdir -p ~/.ssh
    ssh-keygen -t ed25519 -f ~/.ssh/git-signing -C "git signing"
    ```

3.  Tell Git to sign every commit with it:

    ``` bash
    git config --global gpg.format ssh
    git config --global user.signingkey ~/.ssh/git-signing.pub
    git config --global commit.gpgsign true
    ```

4.  Show your public key, then copy the whole line. Never share the file without `.pub`; that one is private.

    ``` bash
    cat ~/.ssh/git-signing.pub
    ```

5.  On GitHub, open [Add new SSH key](https://github.com/settings/ssh/new). Give it a title, change **Key type** to **Signing Key**, paste the key, and select **Add SSH key**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/sign-1-key-dark.png"><img src="images/sign-1-key.png" alt="Add new SSH key form with the key type set to Signing Key"></picture>

6.  Commit and push something, then open your pull request’s **Commits** tab. Look for **Verified**.

    <picture><source media="(prefers-color-scheme: dark)" srcset="images/sign-2-verified-dark.png"><img src="images/sign-2-verified.png" alt="Pull request commits with the Verified badge ringed"></picture>

### If it doesn’t work

| You see | Try this |
|----|----|
| Unverified | The key was probably added as an Authentication Key. Add it again as a Signing Key. |
| Still Unverified | Run `git config user.email`. That address must be verified in your [GitHub email settings](https://github.com/settings/emails). |
| No badge | The commit isn’t signed. Repeat step 3, then make a new commit. |
| It works on one computer only | Repeat the steps on each computer. AI coding tools that run in the cloud need their own setup. |

### When signing becomes required

One unsigned commit on your branch can block the whole pull request, even with squash merging. To sign the commits already on your own branch, run:

``` bash
git fetch origin
git rebase --force-rebase origin/main
git push --force-with-lease
```

This rewrites the branch, so check first that nobody else is working on it. From a fork, sync the fork before you start.

## Where to talk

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

## Staying safe

- **Found a vulnerability?** Don’t post it publicly. Use Security → Report a vulnerability if the repository offers it, or message an organization owner privately. See the [security policy](https://github.com/Pick-Your-AI/.github/blob/main/SECURITY.md).
- **Leaked a key?** Revoke it first, then tell an owner. Deleting the commit isn’t enough.
- **Use your own account.** Never share keys or tokens, or paste them into issues, pull requests or logs.

### Spam or abuse

Open the comment’s **…** menu and choose **Report content**. Please don’t argue back; a maintainer will handle it.

Last checked against GitHub on December 10, 2026. Squash merging and keeping pull requests small are recommendations.

------------------------------------------------------------------------

Pick Your AI is a volunteer project that is being set up as a non-profit. [pickyour.ai](https://pickyour.ai)
