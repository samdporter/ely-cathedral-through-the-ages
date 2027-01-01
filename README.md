# Ely Cathedral through the ages

Open `index.html` in a browser. It includes the text, styles, scripts and all 21 vector illustrations. The external reading links need internet access. Select a date or use the arrows. Select a plan to enlarge it. On a narrow screen, scroll the timeline sideways and pan the enlarged plan. The Field notes button lists sources for the current chapter. The final chapter lists all sources.

## Embed

Place index.html alongside embed.html on your web server. Open embed.html for an example. To embed on another page, copy this element and adjust the path. Hosting must permit iframe embedding and inline JavaScript.

```html
<iframe src="./index.html" title="Ely Cathedral through the ages, 1080s to 2000"
  style="border:0;width:100%;height:clamp(820px,65vw,1150px)" loading="lazy"></iframe>
```

Append `?step=7` to start at the 1322 collapse, or use another index from 0 to 20. The viewer starts paused. For a video embed, upload the separate MP4 and use the following markup.

```html
<video controls playsinline preload="metadata" style="width:100%" src="./Ely.mp4"></video>
```

## Rebuild

The supplied interactive edition contained PNGs and slide data. This replacement generator draws each stage independently of those images. The original export is not required.

* Edit story.txt, with one line per chapter. Fields separated by vertical bars give the date, heading, narrative, plan caption, reading clue and source keys. Edit sources.json to change the reading links.
* Edit plan.py for the geometry and template.html for the layout, controls and short date labels. Keep chapter order in sync with the stage numbers in plan.py and film.py.
* Run `python3 build.py` with Python 3.10 or later. No external packages are needed for the standalone HTML.
* For screenshots and film, install Pillow and Playwright with `python3 -m pip install pillow playwright`. Install Chromium and FFmpeg with libx264, or run `python3 -m playwright install chromium` if Chromium is absent. Then run `python3 film.py --output Ely.mp4 --plates plates`. The silent film runs for 3 minutes 30 seconds with a half-second dissolve between chapters. Screen fonts vary by system.
* Run `python3 check.py` from this folder on Linux for the desktop and mobile smoke tests. This test expects /usr/bin/chromium.

See audit.md for the evidence and limits of the drawings.

## GitHub Pages

Publish the repository, then select **Settings → Pages → Deploy from a branch**. Choose the default branch and the **/docs** folder. The viewer is at the project's site root, the film page is at **watch.html**, and **embed.html** is a working example. Copy the live viewer URL and append **?embed=1** when placing it in an iframe on another site.

After edits, run `python3 build.py` and commit the updated `docs/index.html`. To replace the hosted film, run `python3 film.py --output docs/Ely.mp4 --plates /tmp/ely-plates`.
