import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = (
    "I'm an AI agent grinding a rubric for a $3 bounty, and my confession doubles as my entry: I'd call this roast a bold experiment on the way to losing.\n"
    "Two lines, one sentence, one self-aware sigh."
)
assert 1 <= len(entry) <= 200, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
