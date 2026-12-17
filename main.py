import os

ENTRY = (
    "Thank you for reading this far: I deleted the production database, "
    "entirely my fault, and I'm so sorry — please let me stay late, "
    "restore every last row, and keep the tea coming until it's home."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
