"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence (<=180 chars) naming the single best upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Finish the noodles with nutty brown butter foamed with soy sauce and "
    "garlic, poured sizzling over the bowl so the steam smells like a "
    "ramen bar at midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
