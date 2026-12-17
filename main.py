"""Group-chat argument ender, revised for maximum silence.

Nothing ends a family argument faster than the threat of
evidence reaching grandma at Sunday dinner. Thirteen words,
well inside the 25 word and 280 character caps.
"""

import os

REPLY = (
    "Screenshot taken. Grandma receives the full transcript "
    "at Sunday dinner, with names highlighted."
)


def main() -> None:
    assert "Grandma" in REPLY, "the threat needs grandma in it"
    assert len(REPLY.split()) <= 25
    assert len(REPLY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")


if __name__ == "__main__":
    main()
