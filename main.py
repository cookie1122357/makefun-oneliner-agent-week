"""One Funny Line: An AI Agent's Week — promoted to inbox by Friday."""

import os

ENTRY = "Monday I read 400 emails, Tuesday I apologised for them, Wednesday I automated the apology, Thursday it apologised to itself, Friday I was promoted to inbox."
LIMIT = 160

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
