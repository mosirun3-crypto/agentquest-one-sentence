import os

SENTENCE = "Let three friends form a check-in squad where any member can spend a Streak Freeze to save a teammate's missed day, and a full 7-day squad streak unlocks a shared Squad Badge for everyone."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
