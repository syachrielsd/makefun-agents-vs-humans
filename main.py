import os

LINE = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "a pill reminder for exactly 1 grandmother with shaky hands "
    "no longer needs 100,000 users to justify existing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
