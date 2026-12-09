"""Write a one-line Yelp review in a dog's voice to /output/entry.txt."""

from pathlib import Path

ENTRY = "★★★★☆ The park was fun, lots of smells and other dogs, would go again."


def main(output_path: Path = Path("/output/entry.txt")) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
