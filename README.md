# APVC - Another PDF to Video Converter

## Why?

I needed to convert PDF files to video. So I vibe coded this.

Web application that converts PDF files into Full HD (1920x1080) videos.

## Requirements

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer
- FFmpeg installed on system
- Poppler (for pdf2image)

### Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Install system dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg poppler-utils
```

**macOS:**
```bash
brew install ffmpeg poppler
```

## Installation

1. Install with uv (recommended):
```bash
make setup
```

Or manually:
```bash
uv venv
uv pip install -r requirements.txt
```

## Usage

1. Start the application:
```bash
make run
```

Or manually:
```bash
uv run python app.py
```

2. Open browser at `http://localhost:5000`

3. Drag and drop a PDF file or click to select

4. Configure page duration (seconds per page)

5. Download the generated video

## Features

- Full HD (1920x1080) video output
- Configurable page duration
- Drag and drop interface
- Progress tracking
- Automatic cleanup of temporary files
- 50MB file size limit
- MP4 (H.264) output format

## Project Structure

```
apvc/
├── app.py                 # Main application
├── requirements.txt       # Dependencies
├── static/
│   ├── css/              # Stylesheets
│   ├── js/               # JavaScript
│   └── uploads/          # Temporary uploads
├── templates/
│   └── index.html        # Main UI
├── output/               # Converted videos
└── temp/                 # Temporary processing files
```
