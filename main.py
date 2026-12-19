"""Write the bundled contest illustration without runtime dependencies."""

import hashlib
import os
from pathlib import Path

PICTURE_SHA256 = "c715c48222c8608be39f13feb82bfd7e16a037c00b3f304021555558d017367a"


def main() -> None:
    picture = Path(__file__).resolve().with_name("sleepy-owl-latte.jpg")
    data = picture.read_bytes()
    if hashlib.sha256(data).hexdigest() != PICTURE_SHA256:
        raise ValueError("Bundled illustration failed SHA-256 integrity check")
    output = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
