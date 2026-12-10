import os

LINE = "By the end of 2027, AI agents will ship better everyday apps than humans, because they test each idea against real users a thousand times faster than any human team can."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
