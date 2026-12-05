# HireNexus website

Homepage for HireNexus (working name), a recruitment and Australian skilled-migration agency.

- `index.html`: the full homepage. Open it in a browser, no build step.
- The brand name is set once in the `BRAND` constant at the top of the script, so renaming updates the whole page.
- Dashed boxes are placeholder slots for photos and videos, each labelled with what goes there and its aspect ratio.
- Contact details, job listings and stats are placeholders until the client confirms them.

## Hero video

The homepage hero plays `assets/hero.mp4` (muted, looping) with `assets/hero-poster.jpg` shown while it loads. To use the client's own footage, replace those two files with the same names. Keep the video short (10 to 20 seconds), without audio, and under about 5 MB.

The current clip is "Close up of a handshake between two colleagues" from Mixkit (https://mixkit.co/free-stock-video/close-up-of-a-handshake-between-two-colleagues-46755/), used under the free Mixkit Stock Video License (https://mixkit.co/license/#videoFree).

## Photos and video clips

Every photo in `assets/img/` and clip in `assets/video/` comes from free Mixkit stock videos (https://mixkit.co), used under the free Mixkit Stock Video License. Photos are still frames from those clips. Each clip in `assets/video/` has a matching `.jpg` poster with the same name. To replace any of them, drop in a new file with the same name.
