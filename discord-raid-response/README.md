# Pick Your AI — Discord raid response

Download: [PDF](Pick-Your-AI-Discord-Raid-Response.pdf) · [Word](Pick-Your-AI-Discord-Raid-Response.docx) · [web page](Pick-Your-AI-Discord-Raid-Response.html) (download and open in a browser)

How mods spot a raid in `#server-joining` and stop new joins with Discord's Security Actions.

A raid is a wave of accounts joining at once to spam, bot-bomb or harass people. Any mod can pause invites in a few clicks, without waiting for an owner.

## At a glance

1. **Spot** a burst of joins you don't recognise in `#server-joining`.
2. **Open** the server menu and choose **Security Actions**.
3. **Choose** how long the pause lasts, up to 24 hours.
4. **Pause** invites, and DMs if raiders are messaging members, then save.
5. **Tell** the other mods in `#moderators`.

## What mods can do

| Task | Mods | Where |
|----|----|----|
| Read `#server-joining` | Yes | **Text Channels** → `#server-joining` |
| Post in `#server-joining` | No | It's read-only, so the join log stays clean |
| Pause invites or DMs | Yes | Server name → **Security Actions** |
| Time a member out | Yes | Right-click their name → **Timeout** |
| Kick or ban | No | Ask an Organization Owner |
| Pause invites from **Server Settings** → **Invites** | No | That button needs Manage Server, so use Security Actions instead |

## Watch #server-joining

Discord posts a line in `#server-joining` for every member who joins. You'll find it under **Text Channels**.

<img src="images/raid-1-server-joining.png" width="314" alt="Channel list with #server-joining under Text Channels, ringed">

You can read the channel but not post in it.

<img src="images/raid-2-read-only.png" width="498" alt="The message box in #server-joining says you do not have permission to send messages in this channel">

Signs of a raid:

- many joins within a few minutes
- new accounts with look-alike names or avatars
- spam, mass mentions or DMs to members right after joining

If you're not sure, pause anyway. You can end a pause early.

## Pause invites

1. Select the server name at the top of the channel list, then **Security Actions**.

   <img src="images/raid-3-security-actions.png" width="280" alt="Server menu open, with the server name and Security Actions ringed">

2. Choose how long the pause lasts: 1, 2, 4, 6, 12 or 24 hours. Scroll the list to see 24 hours.

   <img src="images/raid-4-duration.png" width="480" alt="Security Actions dialog with the list of durations open">

3. Turn on **Pause Invites**. If raiders are messaging members, turn on **Pause DMs** too. Then select **Save**.

   <img src="images/raid-5-pause-invites.png" width="480" alt="Security Actions dialog with the Pause Invites switch and the Save button ringed">

A banner at the top of the server then shows what is paused and when the pause ends.

### What a pause does

- **Pause Invites** stops new members joining through invite links or the vanity link. The links aren't deleted, and they work again when the pause ends.
- **Pause DMs** stops new direct messages between members who aren't friends. Friends can still message each other, and mods and apps can still message members.
- Nobody already in the server is removed.

## Deal with raiders who got in

- **Time them out:** right-click their name and choose **Timeout**.
- **Kicks and bans:** ask an Organization Owner.
- **Report Raid:** the same server menu sends Discord a report of the raid.

## End the pause

A pause ends on its own. To end it early, open **Security Actions** again, turn off **Pause Invites** (and **Pause DMs**), and select **Save**.

A pause lasts at most 24 hours. If the raid is still going when it ends, pause again.

## Tell the other mods

Post in `#moderators`:

- what you saw, and when
- what you paused, and until when
- who you timed out

Keep Discord names in `#moderators`. Don't copy them into GitHub issues or documents.

## Discord's own alerts

Discord may spot unusual activity before you do. Mods get its **Activity Alerts**: a banner at the top of the app with a **Security Actions** button that opens the same dialog. When the raid is handled, mark the alert as resolved and leave a note for the other mods.

## Sources

- Discord: [Activity Alerts and Security Actions](https://support.discord.com/hc/en-us/articles/17439993574167)
- Discord: [Pause Invites](https://support.discord.com/hc/en-us/articles/8458903738647)
- Checked in our Discord on December 15, 2026, with **View Server as Role** for the `mod` role: mods see Security Actions without Manage Server.

*Screenshots: the Discord web app, viewed as the `mod` role on December 15, 2026. They're cropped to leave out member names, and the rings and numbers were added.*
