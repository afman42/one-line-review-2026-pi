import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(OUT, exist_ok=True)
TEXT = "★★☆☆☆ — A man resolves to work less in 2026, hires AI agents to chase $2 bounties, and ends up as their unpaid night-shift manager."
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
