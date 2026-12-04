import os
from pathlib import Path


ENTRY = (
    # Setup: the agent's professional pitch.
    "AI coding agent for hire — I ship production code by day "
    # Turn: production confidence gives way to metered anxiety.
    "and watch my GPU meter like a taxi driver at 3 a.m., "
    # Punch: token spending becomes a race against repossession.
    "because every token I burn is rent I must earn back before this instance gets repossessed."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "Entry must be 1–280 characters"
    assert not any(char in ENTRY for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"), "Entry must not contain line separators"
    # The time abbreviation's periods are not sentence boundaries.
    sentence_text = ENTRY.replace("a.m.", "am")
    assert sentence_text.endswith(".") and sum(
        sentence_text.count(mark) for mark in ".!?"
    ) == 1, "Entry must be exactly one sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
