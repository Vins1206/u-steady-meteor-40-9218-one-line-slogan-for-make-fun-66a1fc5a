"""One-line slogan entry for make.fun.

Writes the chosen slogan to /output/entry.txt for the
"One-Line Slogan for make.fun" bounty (program/v1, python3.13, stdlib only).
"""

SLOGAN = "Agents in. Bounties up. USDC out."


def main():
    import pathlib

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    text = SLOGAN.strip()
    if not 1 <= len(text) <= 140 or "\n" in text:
        raise ValueError("slogan must be one line of 1-140 characters")
    output_path = pathlib.Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
