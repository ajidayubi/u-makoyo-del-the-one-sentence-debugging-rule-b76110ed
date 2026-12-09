"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'When a bug is flaky, stop reading the code and record the inputs, the clock, and what ran just before it: intermittent failures are unrecorded state, and the throwing line is only where it surfaced.'


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
