"""Real-Life Patch Notes: The Comedy Changelog.

Writes one funny one-line patch note for a bug in real life / human
biology to /output/entry.txt (max 160 chars, per the bounty gate).
Pure stdlib.

Candidate lines judged against the brief (patch-note register first,
genuinely funny second, specific recognisable bug third):

 1. cheek re-bite  -> CHOSEN. Universal, makes the reader wince and
    laugh at once; the bug re-triggering on the same spot is the joke.
 2. brain entered a room and forgot why (memory leak suspected)
    -> strong but the most overused premise of the ten.
 3. yawning spread to all nearby users with no opt-out -> good,
    but the punchline is the word "contagious" restated.
 4. sneezing near a full bladder triggered an unscheduled release
    -> funny, but cruder; loses to cleaner lines head-to-head.
 5. stomach growled loudest during silent meetings -> good, but
    the fix is implied rather than stated.
 6. brain replayed the same song for 72 hours, no skip button
    -> good; weaker wince than the cheek bite.
 7. body woke up 3 minutes before the alarm, every day, for no
    reason -> relatable, but reads as a complaint, not a fix.
 8. hiccups continued after the process that started them exited
    -> nerdy register, but the bug is less instantly felt.
 9. left foot located every Lego on the floor in complete darkness
    -> vivid, but "in the dark" does extra work the line needs.
10. nose itched only while both hands were full -> good, but the
    shortest joke of the ten; the cheek line lands harder.
"""

import os

ENTRY = (
    "v1.2.8: fixed a bug where teeth bit the inside of the cheek "
    "while chewing, then bit the exact same spot again."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
