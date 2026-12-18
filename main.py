from pathlib import Path

# Cold-email subject formula, rebuilt away from the competitor-playbook
# cluster: a specific noticed flaw plus a tiny made-for-you fix.
# Curiosity opens it; the 40-second promise makes replying feel free.
TEXT = (
    "Formula: {name}, noticed {specific flaw} on {asset} — "
    "made you a 40-sec fix (no pitch)? Example: Maya, noticed "
    "your booking page hides prices on mobile — 40-sec fix inside?"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if len(TEXT.split()) >= 40:
        raise ValueError("formula plus example under 40 words")
    if TEXT.count("{") != 3:
        raise ValueError("three fill-in slots")
    if TEXT.count("40-sec fix") != 2:
        raise ValueError("formula and example share the offer")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
