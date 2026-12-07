#!/usr/bin/env python3
import os
JOKE = 'I asked my AI assistant to forget my ex, so now it gaslights me by saying she never existed either.'
assert 1 <= len(JOKE) <= 280 and "\n" not in JOKE and JOKE.strip()
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(JOKE + "\n")
print(JOKE)
