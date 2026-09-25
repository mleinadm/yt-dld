#!/usr/bin/env python3
"""
Batch-download YouTube videos as 128k MP3s using yt-dlp.

Edit the URLS list below, then run:
    python3 download_mp3s.py

Requires:
    - yt-dlp installed (e.g. `uv tool install yt-dlp`)
    - ffmpeg installed (e.g. `brew install ffmpeg`)
"""

import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------------
# Add your YouTube URLs here, one per line.
# ---------------------------------------------------------------------
URLS = [

'https://www.youtube.com/watch?v=JA_qxNwixfY&list=RDJA_qxNwixfY&start_radio=1',
'https://www.youtube.com/watch?v=FRnhug1v6-E&list=RDFRnhug1v6-E&start_radio=1',
'https://www.youtube.com/watch?v=YPAXYPWM6-M&list=RDYPAXYPWM6-M&start_radio=1',
'https://www.youtube.com/watch?v=MMg-VVxwU0I&list=RDMMg-VVxwU0I&start_radio=1',
'https://www.youtube.com/watch?v=XUdkBSm1fKs&list=RDXUdkBSm1fKs&start_radio=1',
'https://www.youtube.com/watch?v=yuiIOPBHuhA&list=RDyuiIOPBHuhA&start_radio=1',
'https://www.youtube.com/watch?v=wrOuCNwFtls&list=RDwrOuCNwFtls&start_radio=1',
'https://www.youtube.com/watch?v=-eR5CtF9qJQ&list=RD-eR5CtF9qJQ&start_radio=1',
'https://www.youtube.com/watch?v=m4hfpaFwe7U&list=RDm4hfpaFwe7U&start_radio=1',
'https://www.youtube.com/watch?v=9nlyoI2AqFU&list=RD9nlyoI2AqFU&start_radio=1'

]

# Where finished MP3s should be saved.
OUTPUT_DIR = Path("/Users/tx/Downloads/mix")

# Where failed URLs get logged, for easy retrying.
LOG_FILE = OUTPUT_DIR / "download_errors.log"


def download(url: str) -> bool:
    """Download a single URL as a 128k MP3. Returns True on success."""
    cmd = [
        "yt-dlp",
        "--cookies-from-browser", "chrome",
        "--js-runtimes", "node",
        "--remote-components", "ejs:github",
        "--extractor-args", "youtube:player_client=tv,web",
        "-x",
        "--audio-format", "mp3",
        "--audio-quality", "128k",
        "--embed-thumbnail",
        "--add-metadata",
        "--no-playlist",
        "-o", str(OUTPUT_DIR / "%(title)s.%(ext)s"),
        url,
    ]
    result = subprocess.run(cmd)
    return result.returncode == 0


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    failed = []
    total = len(URLS)

    for i, url in enumerate(URLS, start=1):
        print("-" * 40)
        print(f"[{i}/{total}] Downloading: {url}")

        ok = download(url)
        if not ok:
            failed.append(url)
            print(f"  -> FAILED: {url}")

    print("-" * 40)
    succeeded = total - len(failed)
    print(f"Done. {succeeded}/{total} succeeded, {len(failed)} failed.")

    if failed:
        LOG_FILE.write_text("\n".join(failed) + "\n")
        print(f"Failed URLs saved to: {LOG_FILE}")
        sys.exit(1)


if __name__ == "__main__":
    main()
