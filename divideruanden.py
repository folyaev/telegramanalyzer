import argparse
import re
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Split words into RU and EN lists.")
    parser.add_argument(
        "--input",
        default="data/output/words_list.txt",
        help="Path to source words list.",
    )
    parser.add_argument(
        "--ru-output",
        default="data/output/russian_words.txt",
        help="Path to write Russian words.",
    )
    parser.add_argument(
        "--en-output",
        default="data/output/english_words.txt",
        help="Path to write English words.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input)
    ru_path = Path(args.ru_output)
    en_path = Path(args.en_output)
    ru_path.parent.mkdir(parents=True, exist_ok=True)
    en_path.parent.mkdir(parents=True, exist_ok=True)

    russian_pattern = re.compile(r"^[а-яА-ЯёЁ]+$")
    english_pattern = re.compile(r"^[a-zA-Z]+$")
    russian_words = []
    english_words = []

    with input_path.open("r", encoding="utf-8") as file:
        for line in file:
            word = line.strip()
            if russian_pattern.match(word):
                russian_words.append(word)
            elif english_pattern.match(word):
                english_words.append(word)

    with ru_path.open("w", encoding="utf-8") as file:
        for word in russian_words:
            file.write(f"{word}\n")

    with en_path.open("w", encoding="utf-8") as file:
        for word in english_words:
            file.write(f"{word}\n")

    print(f"Saved RU words: {len(russian_words)} -> {ru_path}")
    print(f"Saved EN words: {len(english_words)} -> {en_path}")


if __name__ == "__main__":
    main()
