"""One sentence, one excuse: the GPS that gave career advice.

The joke avoids traffic and pet cliches; the twist is that a navigation
prompt, repeated often enough, starts sounding like life guidance.
"""

EXCUSE = (
    "Sorry I'm late \u2014 my GPS said 'recalculating' so many times "
    "I started taking it as career advice."
)


def main() -> None:
    """Write the single excuse sentence to the entry file."""
    import os
    from pathlib import Path

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

