"""The Printer Finally Answers — one line, 110 characters.

Deterministic: writes the same fixed text on every run, stdlib only,
no network, no randomness, no time dependence. The line answers all
three prompts at once — jams, error codes, thumps — in the printer's
counted-sheets voice, and lands its twist on manners.
"""

from pathlib import Path

ENTRY = "Jams: 4,127. Errors: ignored. Thumps: 9. I've printed 40,000 pages for you, and not once have you said please."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Verify the round-trip: what was written is exactly the entry, one line.
    written = out.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 240, "entry must be 1-240 characters"
    assert "\n" not in written, "entry must be one line"

if __name__ == "__main__":
    main()
