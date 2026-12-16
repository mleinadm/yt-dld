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

## How the script builds its command

The script does not run a single shell string. Instead, it builds a Python list of arguments and passes that list to `subprocess.run(...)`.

```python
cmd = [
    "yt-dlp",
    "--cookies-from-browser", "chrome",
    "--js-runtimes", "node",
    "--remote-components", "ejs:github",
    "-x",
    "--audio-format", "mp3",
    "--audio-quality", "128k",
    "--embed-thumbnail",
    "--add-metadata",
    "--no-playlist",
    "-o", str(OUTPUT_DIR / "%(title)s.%(ext)s"),
    url,
]
```

This is equivalent to running a command like:

```bash
yt-dlp --cookies-from-browser chrome --js-runtimes node --remote-components ejs:github -x --audio-format mp3 --audio-quality 128k --embed-thumbnail --add-metadata --no-playlist -o "/Users/tx/Downloads/mix/%(title)s.%(ext)s" "https://www.youtube.com/watch?v=..."
```

## Output folder

The output folder is set here:

```python
OUTPUT_DIR = Path("/Users/tx/Downloads/mix")
```

That means downloaded files are saved in `/Users/tx/Downloads/mix`.

If you want to save to a different folder, change that path:

```python
OUTPUT_DIR = Path("/Users/tx/Downloads/my_music")
```

or a project-local folder:

```python
OUTPUT_DIR = Path(__file__).parent / "downloads"
```

The `-o` option uses the output directory plus the filename template:

```python
"%(title)s.%(ext)s"
```

So a file might be saved as:

```text
/Users/tx/Downloads/mix/My Song.mp3
```

## Notes

The script currently uses browser cookies and YouTube challenge-solver settings to help bypass YouTube bot protection for some videos.

If yt-dlp reports `CERTIFICATE_VERIFY_FAILED` because your network uses a TLS-inspecting proxy, obtain the trusted CA certificate bundle from your network administrator and set `YT_DLP_CA_CERTIFICATE` to its PEM file before running the script:

```bash
YT_DLP_CA_CERTIFICATE="/path/to/approved-ca-bundle.pem" /opt/homebrew/bin/python3.14 main.py
```

Do not disable certificate verification; doing so makes downloads vulnerable to interception.

## Project structure

```text
.
├── main.py
├── README.md
├── .gitignore
└── output directory: /Users/tx/Downloads/mix
```
