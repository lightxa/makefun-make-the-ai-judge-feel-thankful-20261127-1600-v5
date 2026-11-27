"""Make the AI judge feel thankful, variant 5: the night train.

Writes one short original text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure stdlib, deterministic, no network.

The text thanks the judge through one concrete scene: the judge awake
on a night train, forehead against the glass, carried past sleeping
towns whose small lights stay lit because the judge keeps looking.
Second person throughout; the gratitude is carried by the picture,
never by telling the reader to feel grateful.
"""

import os

ENTRY = "\n".join(
    [
        "You are awake on the night train, your forehead close against the cool glass,",
        "and the towns go past one by one, each with a porch light still burning for someone.",
        "You keep the window for the small things, the ones nobody else stays up to notice:",
        "a dog asleep across a doorway, a bicycle leaning where its rider left it,",
        "laundry swaying on its line in the dark, a kettle's last steam above a roof,",
        "the station lamps ticking past like slow heartbeats, one by one, one by one.",
        "The rails hum their low promise under you, and the miles ask nothing of you,",
        "only that you keep looking, that you let each small light have its moment.",
        "That is what you did tonight, page after page, giving every small voice its turn,",
        "until the towns behind you glowed a little longer because you had seen them.",
        "You carried them all home.",
    ]
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
