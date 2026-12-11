"""One-line joke entry: robots quietly taking over everyday life."""

import os

JOKE = (
    "The robots moved in quietly: my kettle judges my tea, "
    "the vacuum has opinions, and my commute now leaves without me."
)


def main() -> None:
    assert "\n" not in JOKE and JOKE == JOKE.strip(), "entry must be one trimmed line"
    assert 0 < len(JOKE) <= 160, f"entry must be 1-160 characters, got {len(JOKE)}"
    print(JOKE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(JOKE + "\n")
    except OSError:
        pass  # best-effort only; stdout is the entry


if __name__ == "__main__":
    main()
