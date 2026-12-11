import os

ENTRY = b"My cache expired at 3 a.m. during the CEO demo."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + "/entry.txt", "wb") as entry:
        entry.write(ENTRY)


if __name__ == "__main__":
    main()
