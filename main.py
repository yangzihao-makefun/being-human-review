import os

# Being human reviewed like a game: graphics up,
# maintenance brutal, taxes unexplained.
# Revised: sleep, snacks, validation — daily maintenance listed.
LINE = '★★★☆☆ Beautiful graphics, brutal maintenance — needs sleep, snacks and validation daily, and the tutorial never explains taxes.'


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
