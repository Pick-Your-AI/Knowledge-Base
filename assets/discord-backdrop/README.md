# Discord video backdrops

Pick Your AI backgrounds for Discord video calls (and any other app that takes a 16:9 background image). Each is 1920 × 1080 PNG, under 1 MB, well inside Discord's 10 MB limit for custom backgrounds.

| | Logo top left | Logo top right |
| --- | --- | --- |
| **Dark** | [`discord-backdrop-dark-left.png`](discord-backdrop-dark-left.png) | [`discord-backdrop-dark-right.png`](discord-backdrop-dark-right.png) |
| **Light** | [`discord-backdrop-light-left.png`](discord-backdrop-light-left.png) | [`discord-backdrop-light-right.png`](discord-backdrop-light-right.png) |

`left` and `right` in a file name are the side the logo is on. Every file also has a `-preflipped` twin (for example `discord-backdrop-dark-left-preflipped.png`). See [Mirroring](#mirroring) before you pick one.

## Which file to use

1. **Start with the plain file, not `-preflipped`.**
2. **Pick the side for the logo.** You sit in the middle of the frame; put the logo on the side your head and shoulders cover least. "Left" and "right" are as the people watching you see it.
3. **Pick dark or light** to suit your room and lighting. Dark is the default look of Pick Your AI's interfaces.

To set it in Discord: **User Settings → Voice & Video → Video Background**, then add your own image. Custom uploads are a Discord Nitro feature; see Discord's [video backgrounds help article](https://support.discord.com/hc/articles/4413490191127).

## Mirroring

Discord mirrors **your own preview** of your camera, like a mirror, but sends the unmirrored picture to everyone else. So with the plain file:

- **In your own preview** the logo and text look backwards, and the logo sits on the opposite side. That is expected.
- **Everyone watching you** sees it the right way round, on the side the file name says.

Use the `-preflipped` file only if the people watching you report that the logo is backwards. That happens when something mirrors the video you send, for example an OBS "Flip horizontal" filter feeding the OBS virtual camera, or some capture tools and clients. A pre-flipped file is the plain one reversed left to right, so after that mirroring viewers again see the logo correctly, on the side its name says.

The pre-flipped files contain a reversed logo on purpose, only so that it reads correctly after mirroring. Never use them anywhere else; for any other use take the logo from the [brand kit](https://github.com/Pick-Your-AI/pick-your-ai-brand-kit/tree/main/logo).

## Rebuilding

```sh
CHROMIUM=/path/to/chromium python3 assets/discord-backdrop/build.py
```

[`build.py`](build.py) writes the SVG sources in [`sources/`](sources/) and renders all eight PNGs with headless Chromium. Edit the script, not the generated files.

## Provenance

- **Files:** the eight PNGs above and the four SVGs in `sources/`. Made for Discord video backgrounds; not used elsewhere yet.
- **Date:** 2026-12-10 (UTC).
- **Tool:** [`build.py`](build.py), rendered with Chromium 158.0.8127.36 (headless). **No image model was used**, so there is no prompt or seed: the illustration is drawn by the script from brand-palette shapes (dark: `#080e16`, `#042f2e`, `#0f766e`, `#115e59`, `#14b8a6`, `#5eead4`; light: `#f4f8f7`, `#f0fdfa`, `#0f766e`, `#14b8a6`, `#5eead4`). The logo's amber dot is the single amber accent.
- **Logo:** the brand kit's `lockup-horizontal-on-dark.svg` and `lockup-horizontal-on-light.svg` from kit v1.0.1, copied unchanged into `sources/` (SHA-256 `61ec7cf5…` and `c179832c…`, matching the kit's `logo/checksums.txt`) and embedded byte for byte, 96 px mark height, with more than the required clear space.
- **Variants:** dark and light, each with the logo top left and top right, each plain and pre-flipped. The illustration sits on the side away from the logo and the centre is kept clear for the person on camera.
- **Post-processing:** none. Chromium's PNG output is committed as is.
- **Alt text:** "Illustration: a stack of seven teal layers and a few loose modules on a dark navy-to-teal background, with the Pick Your AI logo in the top corner." (Light versions: "…on a pale green-grey background…".)
- **Originals:** the SVG sources in `sources/` are the originals; nothing larger is kept elsewhere.
