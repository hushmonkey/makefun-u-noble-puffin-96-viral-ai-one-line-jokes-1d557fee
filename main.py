import os
JOKE = 'I asked my AI assistant to forget my ex, so now it gaslights me by saying she never existed either.'
assert 1 <= len(JOKE) <= 280 and "\n" not in JOKE and JOKE.strip()
out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
open(out, "w", encoding="utf-8").write(JOKE + "\n")
print(len(JOKE), JOKE)
