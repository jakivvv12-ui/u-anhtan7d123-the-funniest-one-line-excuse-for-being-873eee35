import os

TEXT = (
    "My keycard logged me in at 8:59; the elevator unionized "
    "mid-ride and stopped at every floor for coffee."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
