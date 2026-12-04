"""Build a Converse-compatible image message locally; no AWS request is made."""
import base64
import mimetypes
import sys
from pathlib import Path

SUPPORTED = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".gif": "gif", ".webp": "webp"}

def build_message(path: Path):
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED:
        raise ValueError(f"Unsupported image extension: {suffix}")
    data = path.read_bytes()
    if not data:
        raise ValueError("Image file is empty")
    if len(data) > 5 * 1024 * 1024:
        raise ValueError("Image exceeds this lab's 5 MiB teaching limit")
    return {"role": "user", "content": [
        {"text": "Describe the visible contents of this image. State uncertainty where appropriate."},
        {"image": {"format": SUPPORTED[suffix], "source": {"bytes": data}}}
    ]}

def main():
    if len(sys.argv) != 2:
        print("Usage: python image_request_builder.py path/to/image.png"); return 2
    try:
        message = build_message(Path(sys.argv[1]))
    except (OSError, ValueError) as exc:
        print(f"Cannot prepare image: {exc}"); return 1
    image_block = message["content"][1]["image"]
    print("Prepared Converse message.")
    print("Image format:", image_block["format"])
    print("Image bytes:", len(image_block["source"]["bytes"]))
    print("No image was uploaded and no AWS service was called.")
    return 0
if __name__ == "__main__": raise SystemExit(main())
