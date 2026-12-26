"""A tiny morning confession, delivered as one breath.

The brief, in my own paraphrase: squeeze the fib I mutter at dawn
just to drag myself upright into a single sentence short enough
that a stranger might nod at it before their own alarm goes off.
"""

from pathlib import Path

# The banana is the tell: breakfast was never really on the table.
MORNING_FIB = (
    "Just one more snooze and I'll still have time for a proper "
    "breakfast, I tell myself, knowing I'll be eating a banana "
    "while running for the bus with one shoe half on."
)

CHAR_CEILING = 240
DESTINATION = Path("/output/entry.txt")


def check_the_fib(line: str) -> str:
    """Keep the confession honest about its shape, if nothing else."""
    trimmed = line.strip()
    assert trimmed, "the morning needs at least a few words"
    assert len(trimmed) <= CHAR_CEILING, "too long for one breath"
    # One sentence means one full stop, and it belongs at the very end.
    assert trimmed.endswith("."), "let the thought actually land"
    assert trimmed.count(".") == 1, "no sneaking in a second sentence"
    assert "\n" not in trimmed, "a single line, like a single alarm"
    # Guard the other sentence-enders too, so the count above cannot
    # be dodged by swapping a full stop for a shout or a question.
    assert "!" not in trimmed and "?" not in trimmed, "one ending only"
    assert "  " not in trimmed, "no double spaces from half-awake typing"
    return trimmed


def leave_it_on_the_counter(line: str) -> None:
    """Write the line where the grader expects to find it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = check_the_fib(MORNING_FIB)
    leave_it_on_the_counter(line)
    print(line)


if __name__ == "__main__":
    main()
