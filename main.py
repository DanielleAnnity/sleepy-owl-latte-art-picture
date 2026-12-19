"""Write the bundled contest illustration without runtime dependencies."""

import hashlib
import os
from pathlib import Path

PICTURE_SHA256 = "a6fa38baac856dc89d4bcfa7ca0836b05aaa69b81f08d79c15eb0f19fc951768"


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
