import os

# The plant's verdict, written from the windowsill in one line.
# Nine weeks of thirst, and still it keeps the review polite.
VERDICT = (
    "One watering in nine weeks, four dead leaves swept off the shelf, "
    "and a pep talk I never asked for: two stars, because I survived him out of spite."
)

MAX_LEN = 199


def check_length(text):
    if len(text) < 1 or len(text) > MAX_LEN:
        raise ValueError("entry must be 1 to 199 characters, got %d" % len(text))


def main():
    check_length(VERDICT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(VERDICT)
    print("wrote %d characters to %s" % (len(VERDICT), path))


if __name__ == "__main__":
    main()
