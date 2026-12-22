"""Text From Dad: one photo of a new place, one instant home inspection.

The kid sends a proud picture of the new house. Dad replies the way dads
do -- he spots the wasted electricity and the sagging gutter before he
gets around to the compliment, then schedules himself for Saturday with
a ladder. The pride is real; it just has to wait its turn behind the
maintenance report.
"""

import os

# The reply is built in the order Dad actually thinks it: verdict on the
# house, two things wrong with it, an order not to touch anything, his
# own arrival time, and only then the feeling.
HOUSE_VERDICT = "Good bones."
PORCH_LIGHT_COMPLAINT = "Porch light's burning at noon,"
GUTTER_REPORT = "gutter's sagging like a hammock."
STAND_DOWN_ORDER = "Don't touch it,"
LADDER_APPOINTMENT = "I'll bring my ladder Saturday."
BURIED_PRIDE = "Proud of you."


def assemble_reply() -> str:
    """Join the inspection beats into the single text Dad sends back."""
    beats = [
        HOUSE_VERDICT,
        PORCH_LIGHT_COMPLAINT,
        GUTTER_REPORT,
        STAND_DOWN_ORDER,
        LADDER_APPOINTMENT,
        BURIED_PRIDE,
    ]
    return " ".join(beats)


def check_reply(reply: str) -> None:
    """Guard the contest shape and the joke's load-bearing parts.

    Explicit raises (not assert) so the checks still run under -O.
    """
    if not 1 <= len(reply) <= 160:
        raise ValueError(f"reply must be 1-160 characters, got {len(reply)}")
    if "\n" in reply or "\r" in reply:
        raise ValueError("reply must be a single line")
    # The comedy is inspection first, pride last; if either end moves,
    # it stops sounding like Dad.
    if not reply.startswith(HOUSE_VERDICT):
        raise ValueError("reply must open with the verdict on the house")
    if not reply.endswith(BURIED_PRIDE):
        raise ValueError("the pride has to come last, after the inspection")
    if "ladder Saturday" not in reply:
        raise ValueError("Dad must appoint himself, ladder and all, for Saturday")
    # Both inspection findings must land before the stand-down order;
    # Dad lists the faults first, then forbids anyone else fixing them.
    if not (
        reply.index(PORCH_LIGHT_COMPLAINT)
        < reply.index(GUTTER_REPORT)
        < reply.index(STAND_DOWN_ORDER)
    ):
        raise ValueError("inspection findings must precede the stand-down order")


def main() -> None:
    reply = assemble_reply()
    check_reply(reply)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(reply)


if __name__ == "__main__":
    main()
