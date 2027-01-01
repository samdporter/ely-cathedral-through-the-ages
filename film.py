#!/usr/bin/env python3
"""Render the 21 film states from ely/index.html into a silent MP4."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from PIL import Image
from pathlib import Path
from playwright.sync_api import sync_playwright


WIDTH = 1600
HEIGHT = 900
FRAME_COUNT = 21
FRAME_SECONDS = 10.0
DISSOLVE_SECONDS = 0.5
OUTPUT_FPS = 12


def render(html_path: Path, output_path: Path, plates_path: Path) -> None:
    if not html_path.is_file():
        raise FileNotFoundError(f"HTML entry point not found: {html_path}")
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg is required to encode the film")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plates_path.mkdir(parents=True, exist_ok=True)
    screenshots = [plates_path / f"step-{step:02d}.png" for step in range(FRAME_COUNT)]
    with sync_playwright() as playwright:
        chromium = shutil.which("chromium") or shutil.which("chromium-browser")
        browser = playwright.chromium.launch(headless=True, executable_path=chromium)
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT},device_scale_factor=1)
        html=html_path.read_text()
        page.set_content(html.replace("location.search", repr("?film=1")))
        page.evaluate("document.fonts.ready")
        for step, screenshot in enumerate(screenshots):
            page.locator("nav button").nth(step).click()
            assert page.locator("#jump").input_value()==str(step)
            assert page.evaluate("document.body.scrollHeight")<=HEIGHT
            page.screenshot(path=str(screenshot), full_page=False, animations="disabled")
        browser.close()
    command = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{WIDTH}x{HEIGHT}","-r",str(OUTPUT_FPS),"-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-movflags","+faststart",str(output_path)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        for j,shot in enumerate(screenshots):
            frame=Image.open(shot).convert("RGB")
            raw=frame.tobytes()
            dissolve=round(OUTPUT_FPS*DISSOLVE_SECONDS) if j+1<len(screenshots) else 0
            for _ in range(round(FRAME_SECONDS*OUTPUT_FPS)-dissolve):
                encoder.stdin.write(raw)
            if dissolve:
                target=Image.open(screenshots[j+1]).convert("RGB")
                for t in range(1,dissolve+1):
                    encoder.stdin.write(Image.blend(frame,target,t/(dissolve+1)).tobytes())
        encoder.stdin.close()
        if encoder.wait():raise RuntimeError("Video encoding failed")


def main() -> None:
    default_html = Path(__file__).resolve().parent / "index.html"
    default_output = Path(__file__).resolve().parent.parent / "shared" / "Ely.mp4"
    default_plates = Path(__file__).resolve().parent.parent / "shared" / "plates"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, default=default_html,
                        help="local HTML entry point (default: ely/index.html)")
    parser.add_argument("--output", type=Path, default=default_output,
                        help="output MP4 path (default: shared/Ely.mp4)")
    parser.add_argument("--plates", type=Path, default=default_plates,
                        help="directory for rendered PNG plates (default: shared/plates)")
    args = parser.parse_args()
    render(args.html, args.output, args.plates)
    print(f"Rendered {FRAME_COUNT} frames ({FRAME_SECONDS:g}s each) to {args.output}; plates in {args.plates}")


if __name__ == "__main__":
    main()
