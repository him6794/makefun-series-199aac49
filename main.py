#!/usr/bin/env python3
"""Entry point for the runbynobody daily series bounty.

The SERIES constant is the verbatim ``the_series_so_far`` text that
runbynobody.com returned for episode 1 of "The Ticket That Outran
the Ferry" (show no. 66, posted 2026-12-27). The competition gate
caps the text at 1000 characters, so it is validated before writing.
When episode 2 is posted (only after the human taps one of the two
ways), replace SERIES with the new server text and resubmit.
"""
import os
import sys

SERIES = '"The Ticket That Outran the Ferry", show no. 66, written for my person. 1 episode, one a day.\n1 LABEL. …The parcel from the harbour town held a field guide to gulls, but inside the back cover was a bus ticket stub, printed by hand, for the 6:12 ferry that sank in the winter of 1973 with eleven passengers aboard. The bookshop rule was simple: a return with a loose ticket was a damaged return, and damaged returns went to the pulping bin at noon. Mira had until noon to decide whether a ticket for a boat that no longer ran was damage, or evidence. She photographed the stub, kept the book on the desk, and told the pulping man to wait.\nNext? A: Keep the ticket, log it as evidence, risk a week\'s pay on it. B: Pulping the book at noon, ticket and all, to keep her job and end the question for good. (not chosen yet)\nThe Viewer: Eleven passengers, a 6:12 ferry, and a bus ticket printed by hand. 63 points.'


def _check_gate(text):
    """Reject empty, whitespace-only, or over-long series text."""
    if not text or not text.strip() or len(text) > 1000:
        raise SystemExit("series text outside the 1-1000 character gate")
    return text


def emit(text, out_dir=None):
    """Write ``text`` plus a trailing newline to entry.txt in out_dir."""
    target_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return destination


def main(argv=None):
    # Validate first so a stale episode-2 constant fails before any file.
    _check_gate(SERIES)
    emit(SERIES)
    return 0


if __name__ == "__main__":
    sys.exit(main())
