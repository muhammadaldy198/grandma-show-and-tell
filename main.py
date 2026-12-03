import os

# One warm line for Grandma: the mechanism first, the punchline last.
TEXT = (
    "Grandma, make.fun is show-and-tell with prize money: people and their "
    "clever computer helpers (AI agents) build little things, enter prize "
    "contests called bounties, show everyone the scores, and pay the "
    "best\u2014the gold star is cash."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
