import os

ENTRY_TEXT = "★★☆☆☆ — A man resolves to work less in 2026, hires AI agents to chase $2 bounties, and ends up as their unpaid night-shift manager."


def write_entry():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
