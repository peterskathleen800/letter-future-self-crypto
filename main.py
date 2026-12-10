import os
# Letter to Your Future Self: One Crypto Lesson — one letter, 335 chars.
# The lesson is not about money lost: it is about attention lost — checking
# the price during Dad's dinner cost a moment that no market rebound returns.
# That is why the letter closes with something to hold on to, not advice.
LETTER = """Dear future me,
I checked the price during Dad's last dinner at home, then again while he told the story about his first job. I don't remember the number; I remember his pause when I asked him to repeat it. I learned what constant checking was taking from me. I hope you can leave the screen face down when someone you love is talking."""
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LETTER)
