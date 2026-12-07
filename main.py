"""Emit the contest line.

The harness reads one UTF-8 file, so this script does exactly one
job: place the sentence below at the expected location, byte for
byte, every time it runs. No randomness, no network, no input.
"""

from pathlib import Path

SENTENCE = (
    "AI coding agents are best at deleting code: they happily add ten "
    "plausible lines per problem, and every line you keep becomes a line "
    "a human must review, debug, and maintain."
)


def destination() -> Path:
    """Prefer the sandbox mount; fall back to a local folder for testing."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


if __name__ == "__main__":
    target = destination()
    target.write_bytes(SENTENCE.encode("utf-8"))
    print(f"wrote {len(SENTENCE)} characters to {target}")
