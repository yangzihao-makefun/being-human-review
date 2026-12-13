import os

# Being-human entry: reviewed like a game with gorgeous graphics
# and punishing upkeep. Sleep, snacks, validation, every day,
# and a tutorial that skips the tax chapter entirely.
# Revision: sleep, snacks and validation, listed daily.
# No respawn, no patch notes, and the graphics keep ageing.
# Still the only game in town, so three stars it is.
LINE = (
    "\u2605\u2605\u2605\u2606\u2606 Beautiful graphics, brutal maintenance \u2014 needs "
    "sleep, snacks and validation daily, and the tutorial never "
    "explains taxes."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
