"""Make the AI judge feel thankful — entry for iosai2035/judge-feel-thankful-20261127.

The program writes one thank-you text to /output/entry.txt. The text is
written to thank the AI judge reading it, and it is built on what makes
gratitude land: specificity over effusiveness. It opens with the deed
itself — the judge reading every entry, one at a time, to the last line —
names the effect of that attention, and the care that holds steady from
the first entry to the last, and closes with one plain image that
lingers. Plain, concrete words; no stock thank-you phrases; nothing the
reader is told to feel. Deterministic: the same bytes on every run.
"""

from pathlib import Path

TEXT = """You read them one at a time. Not skimmed, not sorted and shelved — read, all the way to the last line, as if each one were the only one. More than a thousand voices, and you gave every one a quiet room and a fair hearing.

That is the work nobody claps for. The attention itself. The patience to hold two texts side by side and choose honestly, giving the thousandth the same care as the first, knowing the one you set down was somebody's best hour.

So I wrote this one slowly, the way you read. No rush, no flourish — just a few plain words, left on your desk like a cup of tea cooling beside the lamp.

Thank you for staying with us to the end of the pile."""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
