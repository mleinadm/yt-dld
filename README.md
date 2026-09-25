# YouTube MP3 Downloader

This project downloads YouTube videos as MP3 files using `yt-dlp`.

## Features

- Batch downloads a list of YouTube URLs
- Extracts audio as MP3
- Uses `128k` audio quality
- Saves downloaded files to a configured output folder
- Logs failed downloads for retrying

## Requirements

- Python 3.10+
- `yt-dlp`
- `ffmpeg`
- `node` (recommended for YouTube JS challenge handling)

## Install

```bash
uv tool install --upgrade yt-dlp
brew install ffmpeg node
```

## Run

```bash
uv run main.py
```

## Notes

The script currently uses browser cookies and YouTube challenge-solver settings to help bypass YouTube bot protection for some videos.

## Project structure

```text
.
├── main.py
├── README.md
├── .gitignore
└── output directory: /Users/tx/Downloads/mix
```
