"""One-sentence office joke entry.

The entry program assembles a single joke from ordered text fragments,
validates it against the competition's one-sentence / under-200-characters
rules, and writes the validated sentence to /output/entry.txt.

Pure Python standard library only. No network, no third-party packages.
Deterministic: the same sentence is produced on every run.
"""

import hashlib
import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The joke, kept as ordered fragments so the assembly step is explicit.
# Joined in order they form exactly one sentence of 160 characters.
FRAGMENTS = (
    "The printer on floor three",
    " has been 'warming up' since 2019,",
    " and at this point HR lists it",
    " as a full-time employee with better job security",
    " than the rest of us.",
)

SENTENCE_TERMINATORS = (".", "!", "?")


def build_joke(fragments=FRAGMENTS):
    """Join the ordered fragments into the single entry sentence."""
    return "".join(fragments)


def sentence_count(text):
    """Count sentence-terminating punctuation marks in *text*."""
    return sum(text.count(mark) for mark in SENTENCE_TERMINATORS)


def validate(text):
    """Enforce the competition rules: exactly one sentence, under 200 chars."""
    if sentence_count(text) != 1:
        raise ValueError("entry must be exactly one sentence")
    if len(text) >= MAX_CHARS:
        raise ValueError("entry must be under 200 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated sentence to *path*, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def report(text):
    """Print the entry's length and sha256 so runs can be compared."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("chars:", len(text))
    print("sha256:", digest)
    return digest


def main():
    joke = validate(build_joke())
    write_entry(joke)
    report(joke)


if __name__ == "__main__":
    main()
