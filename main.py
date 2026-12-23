# SPDX-License-Identifier: MIT
"""One image prompt that always works, plus its forced detail.

The prompt is a template, not a scene: [subject] is the only slot,
and everything around it is fixed photographic grammar any subject
can survive -- eye level, a 35mm frame, late side light, a bare
backdrop. A person, a dog, a bicycle, a teapot, a lighthouse:
swap the slot and the picture still reads as one believable photo
taken at one believable moment.

Exactly one concrete detail is forced, and it is the same in every
frame: a thin red string tied to the subject, trailing left. It
attaches to anything (a wrist, a collar, a handle, a branch), it
gives the frame a scale cue and a direction, and its colour is the
one spot the eye lands on. Line two names that detail plainly.
No generic quality words anywhere: concrete nouns do the work.
"""

import os
import sys

LIMIT = 140

# The reusable prompt: one slot, fixed grammar, one forced detail.
PROMPT = (
    "[subject] at eye level, 35mm photo, late side light, "
    "bare backdrop, thin red string tied to it trailing left"
)
# The one concrete visual detail the prompt forces, named plainly.
DETAIL = "thin red string trailing left"

BANNED = ("beautiful", "stunning", "realistic", "highly detailed",
          "8k", "masterpiece")


def build_text() -> str:
    """Assemble the two lines: prompt first, forced detail second."""
    return PROMPT + "\n" + DETAIL


def validate(text: str) -> str:
    """Enforce the gate: two lines, whole file within the limit.

    The gate counts the entire entry.txt (1..140 characters), not
    just the prompt line, so both lines plus their newlines must
    fit -- that is what trimmed "plain background" to the shorter
    "bare backdrop" in the prompt above.
    """
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError("exactly two lines: prompt, then detail")
    prompt, detail = lines
    if not 0 < len(prompt) <= LIMIT:
        raise ValueError(f"prompt {len(prompt)} outside 1..{LIMIT}")
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline written
        raise ValueError(f"file {len(text) + 1} chars over gate {LIMIT}")
    if "[subject]" not in prompt:
        raise ValueError("the prompt must keep its reusable slot")
    if "red string" not in prompt or "trailing left" not in prompt:
        raise ValueError("line one must force the detail line two names")
    if detail != DETAIL:
        raise ValueError("line two names the forced detail plainly")
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"generic quality word banned: {word}")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote prompt {len(PROMPT)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
