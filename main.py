"""Nine Strangers Through Movie Night: a router confession in one line."""

import os

TEXT = "You named me PrettyFlyForAWiFi, told the whole building the password, and now I carry nine strangers through movie night."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
