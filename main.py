"""One Sentence, One Unpopular Truth — entrypoint.

Writes a single unpopular truth (one sentence, 1-200 characters)
to /output/entry.txt. Deterministic, stdlib-only, no I/O besides
the output file, no network, no randomness, no clock.
"""

import os

# The chosen sentence: it flips the popular complaint that phones
# steal our attention into the harder truth that we hand attention
# over to avoid sitting alone with our own thoughts.
SENTENCE = (
    "Your phone isn't stealing your attention, "
    "you're giving it away to avoid sitting alone "
    "with your own thoughts."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate the contract before writing anything.
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    assert SENTENCE.count(".") == 1, "exactly one sentence-ending period"
    assert SENTENCE.endswith("."), "sentence must end with a period"
    assert SENTENCE[0].isupper(), "sentence must start with a capital"
    assert SENTENCE == SENTENCE.strip(), "no leading/trailing whitespace"
    assert "\n" not in SENTENCE, "sentence must not contain a newline"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
