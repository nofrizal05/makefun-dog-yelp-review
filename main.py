"""Write a one-line Yelp review in a dog's voice to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ The vet: smelled like 400 terrified dogs, stole my blood, "
    "inspected my butt, then bribed me with one treat. "
    "Would not recommend. Will return."
)


def main(output_path: Path = Path("/output/entry.txt")) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
