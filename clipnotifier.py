#!/usr/bin/env python3
"""clipnotifier – tiny clipboard watcher with desktop notifications.

Runs an infinite loop that checks the system clipboard every 0.5 seconds.
When the text changes, a native notification is shown via `plyer`.
"""

import time
import sys
from pathlib import Path

try:
    import pyperclip
    from plyer import notification
except ImportError as e:
    sys.stderr.write(
        "Missing dependency. Install with: pip install -r requirements.txt\n"
    )
    raise SystemExit(1)

POLL_INTERVAL = 0.5  # seconds
MAX_PREVIEW_LEN = 250  # characters shown in the notification

def truncate(text: str, max_len: int = MAX_PREVIEW_LEN) -> str:
    """Return a short preview of *text* limited to *max_len* characters."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."

def main() -> None:
    last_text = None
    print("🖋️  clipnotifier started – watching clipboard (Ctrl+C to stop)")
    try:
        while True:
            try:
                current = pyperclip.paste()
            except pyperclip.PyperclipException:
                # Some platforms (e.g., Wayland without a clipboard manager)
                # may raise; just skip this iteration.
                current = None

            if current and current != last_text:
                last_text = current
                preview = truncate(str(current))
                print(f"[+] New clipboard content ({len(current)} chars)")
                notification.notify(
                    title="Clipboard Updated",
                    message=preview,
                    app_name="clipnotifier",
                    timeout=5,
                )
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        print("\n🚪  clipnotifier stopped.")
        sys.exit(0)

if __name__ == "__main__":
    main()
