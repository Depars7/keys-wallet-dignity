"""Emit the sendable late excuse.

Leaving on time was never the problem; leaving as a person who
had remembered everything, dignity included, was the problem.
One fixed line, written identically on every single run.
"""

from os import environ, makedirs
from os.path import join

EXCUSE = (
    "Sorry I'm late — I left on time, then remembered who I am "
    "and went back for my keys, my wallet, and the version of "
    "me that had it together."
)


def apologise() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(EXCUSE)


if __name__ == "__main__":
    apologise()
