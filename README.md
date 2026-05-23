# clipnotifier

A **tiny** clipboard‑watcher that sends a desktop notification whenever the clipboard content changes.

## Features
- Zero‑config – just run it.
- Works on Windows, macOS, and Linux.
- Uses only two lightweight dependencies (`pyperclip` for clipboard access and `plyer` for notifications).
- Minimal code: < 50 lines.

## Installation
```bash
# Clone (or download) the repo
git clone https://github.com/your‑username/clipnotifier.git
cd clipnotifier

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
python clipnotifier.py
```
The script will run indefinitely, printing a brief log line each time it detects a change and popping a native desktop notification.

Press `Ctrl+C` to stop.

## How it works
1. The script polls the clipboard every 0.5 seconds.
2. When the content differs from the previously stored value, it fires `plyer.notification.notify` with the new text (truncated to 250 characters).
3. The loop continues until interrupted.

## Fallback naming
If the repository name `clipnotifier` collides with an existing repo, the project will be renamed to `clipnotifier‑lite` automatically. The code works unchanged.

## License
MIT – see `LICENSE`.
