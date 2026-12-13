"""Write a one-line review of being human to entry.txt."""

import os

REVIEW = "Great graphics and snacks, but most side quests are laundry and my back now makes dial-up noises — ★★★☆☆"
OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_NAME), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
