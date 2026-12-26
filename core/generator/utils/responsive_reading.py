"""Group existing responsive-reading rows without changing their text."""

import re


def _speaker(line: str) -> str:
    plain = re.sub(r"<[^>]*>", "", line)
    match = re.match(r"\s*(인도자|회중)\s*[:：]", plain)
    return match.group(1) if match else ""


def responsive_blocks(headline: str, paired: bool = True) -> list[str]:
    """Pair adjacent leader and congregation rows; keep all other rows alone."""
    lines = [line.strip() for line in headline.splitlines() if line.strip()]
    blocks = []
    index = 0
    while index < len(lines):
        if (paired and _speaker(lines[index]) == "인도자"
                and index + 1 < len(lines)
                and _speaker(lines[index + 1]) == "회중"):
            blocks.append("\n".join(lines[index:index + 2]))
            index += 2
        else:
            blocks.append(lines[index])
            index += 1
    return blocks
