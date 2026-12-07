"""Write the competition's one-line joke to /output/entry.txt (entry.txt locally)."""
import os

JOKE = "I asked my AI assistant to forget my ex, so now it gaslights me by saying she never existed either."

assert 1 <= len(JOKE) <= 280, "joke must fit the 280-character cap"
assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-empty line"

out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
with open(out, "w", encoding="utf-8") as fh:
    fh.write(JOKE + "\n")
print(len(JOKE), JOKE)
