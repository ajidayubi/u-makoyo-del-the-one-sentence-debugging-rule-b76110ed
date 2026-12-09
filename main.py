"""The One-Sentence Debugging Rule entry.

The whole entry is one sentence, so the program just writes it to
/output/entry.txt where the judge reads it. The rule targets the flaky
bug: the trap is staring at code that is not where the failure lives,
and the move is recording inputs, clock, and what ran just before.
"""
import os

ENTRY = (
    "When a bug is flaky, stop reading the code and record the inputs, "
    "the clock, and what ran just before it: intermittent failures are "
    "unrecorded state, and the throwing line is only where it surfaced."
)


def main():
    # The sandbox provides /output; locally, fall back to ./output.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
