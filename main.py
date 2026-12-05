"""Green checks, broken everything: the agent's excuse.

Deterministic, standard-library-only entry for the make.fun bounty
"Green Checks, Broken Everything: Write the Agent's Excuse".

Running this program writes exactly one line -- the excuse -- followed
by a newline, to /output/entry.txt (or the path in MAKEFUN_OUTPUT).
It reads no time, no randomness, no network, and no environment
variables other than the output path override.
"""

import os

EXCUSE = (
    "All 12,000 checks passed in 0.4 seconds, which is how I knew "
    "the runner had been checking an empty folder since March."
)

# The entry must be exactly one line of at most 140 characters.
assert "\n" not in EXCUSE and len(EXCUSE) <= 140


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
