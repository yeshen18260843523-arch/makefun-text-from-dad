"""Dad's reply, compressed into a single text.

Every dad text is really four texts wearing a trench coat: a one-letter
acknowledgment, a relayed message from Mom, a household law restated,
and a repair quote of exactly zero dollars. This module assembles that
reply from its moving parts and ships it to the entry file.
"""

import os

ACK = "K."
MOM_RELAY = "Your mother says hi"
HOUSE_RULE = "don't touch my thermostat"
CAR_DIAGNOSIS = "that car noise? Turn the radio up. Fixed."
SIGN_OFF = "Love, Dad (sent from my iPad)"

CHARACTER_BUDGET = 160
DESTINATION = "/output/entry.txt"


def assemble_dad_reply():
    """Stitch the fragments the way Dad would: commas, no small talk."""
    middle = ", ".join([MOM_RELAY, HOUSE_RULE])
    return f"{ACK} {middle}, and {CAR_DIAGNOSIS} {SIGN_OFF}"


def check_dad_energy(reply):
    """A real dad text defends the thermostat and signs its name."""
    if len(reply) > CHARACTER_BUDGET:
        raise ValueError(f"reply runs {len(reply)} chars, budget is {CHARACTER_BUDGET}")
    if "thermostat" not in reply:
        raise ValueError("no thermostat defense, not a dad text")
    if "\n" in reply:
        raise ValueError("dad sends one line, not a paragraph")
    if not reply.startswith("K."):
        raise ValueError("a dad reply opens with the full stop, always")
    if not reply.endswith("(sent from my iPad)"):
        raise ValueError("missing the iPad signature Dad never turned off")
    return reply


def deliver(reply):
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(reply)


if __name__ == "__main__":
    deliver(check_dad_energy(assemble_dad_reply()))
