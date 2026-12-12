import os

LINE = "'Coffee at home pays for itself,' I whispered yesterday, fat on payday. $612 espresso machine, 2 café runs since; next payday, no whisper: justify the next one out loud at the till, alone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
