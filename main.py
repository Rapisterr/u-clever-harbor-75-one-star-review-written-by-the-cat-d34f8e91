import os

# One-star review, written by the cat: the blind-judge winner among
# 10 candidates. Written to /output/entry.txt, the only file this
# program touches. No input files are read.
LINE = "One star. He billed nine hours to a video call, then blamed me for the typo. I was sitting on the keyboard."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
