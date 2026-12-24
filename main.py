"""Write the entry image: MOONMAIL, No. 42.

The picture is one shop building on a pavement: a fat golden
crescent moon standing on its tips, its belly holding the
shopfront — a coral postbox door with the number 42, two
postage-stamp windows full of envelopes, an envelope-flap
awning, a MOONMAIL sign and a small rocket chimney puffing
stars, craters on the gold so the moon reads at a glance.
Eight shop concepts, the pick and the revision are
recorded in CANDIDATES.md. The image was made with an image
model (allowed by the rules) and is shipped as entry.png
beside this program; this program copies it to the gate path.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Gate: a whole PNG/JPEG, 1024x1024, at most 1 MiB.
    assert 0 < os.path.getsize(src) <= 1_048_576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    # The grader reads /output as another user: keep it readable.
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
