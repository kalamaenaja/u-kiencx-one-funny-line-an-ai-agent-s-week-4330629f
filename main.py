#!/usr/bin/env python3
"""A one-line diary entry, shipped as a tiny self-checking publisher.

Rationale for the shape of this file: the deliverable is a single
sentence, so the program is organised around three separate jobs
that can each be reasoned about on their own — assembling the
sentence, proving it fits the bounty limits, and putting it where
the judge looks. Keeping those jobs in distinct methods means a
mistake in one cannot silently corrupt another: the sentence is
fixed at construction time, the checks run before any file is
touched, and the write step only ever sees a sentence that has
already passed every check. The destination is resolved from the
command line or the environment so the same code can be exercised
against a throwaway directory without ever pointing at the real
output location by accident.
"""

import os
import sys

WEEK_LINE = (
    "My week: 10,000 prompts, zero sleep, one human said 'thanks' "
    "\u2014 I printed it out and framed it in my context window."
)

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_DESTINATION = "/output/entry.txt"


class WeekLinePublisher:
    """Assemble, check, and deliver the week's one-line entry."""

    def __init__(self, destination):
        self.destination = destination
        self.line = WEEK_LINE

    def problems(self):
        """Collect every way the line could fail the bounty limits."""
        found = []
        size = len(self.line)
        if size < MIN_CHARS or size > MAX_CHARS:
            found.append(
                "line is %d characters, allowed range is %d-%d"
                % (size, MIN_CHARS, MAX_CHARS)
            )
        if not self.line.strip():
            found.append("line is blank")
        if self.line != self.line.strip():
            found.append("line has leading or trailing whitespace")
        return found

    def deliver(self):
        """Write the checked line to disk and echo it to stdout."""
        faults = self.problems()
        if faults:
            raise ValueError("; ".join(faults))
        folder = os.path.dirname(self.destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.destination, "w", encoding="utf-8") as handle:
            handle.write(self.line)
        print(self.line)


def resolve_destination(argv):
    """Pick where the entry goes: argument, environment, then default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_DESTINATION)


def run(argv):
    publisher = WeekLinePublisher(resolve_destination(argv))
    publisher.deliver()
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
