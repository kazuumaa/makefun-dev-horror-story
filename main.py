"""One-sentence dev horror story.

A tiny program for the make.fun bounty "The One-Sentence Dev Horror
Story": it writes a single original horror story for developers to
/output/entry.txt. The story is one sentence, under 200 characters,
and names a real developer nightmare.
"""

STORY = (
    "On Friday evening I deployed to production, watched the payment "
    "database vanish, and discovered the only backup was a screenshot "
    "of the schema on my phone."
)

MAX_CHARS = 200


def check_story(text):
    """Make sure the story meets the bounty gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("story is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError("story is over 200 characters")
    # One sentence: ends with a period and has no sentence break inside.
    if not stripped.endswith(".") or ". " in stripped:
        raise ValueError("story must be exactly one sentence")


def main():
    check_story(STORY)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
