import argparse
import sys
from collections import defaultdict
from pathlib import Path

from ruaccent import RUAccent


def parse_args():
    parser = argparse.ArgumentParser(description="Group Russian words by rhyme.")
    parser.add_argument(
        "--input",
        default="data/output/russian_words.txt",
        help="Path to Russian words list.",
    )
    parser.add_argument(
        "--groups-output",
        default="data/output/ru_rhyme_groups.txt",
        help="Path to save rhyme groups.",
    )
    parser.add_argument(
        "--missing-output",
        default="data/output/ru_no_rhymes.txt",
        help="Path to save words without stress/rhyme.",
    )
    return parser.parse_args()


def get_rhyme_part(word_with_stress):
    index = word_with_stress.find("+")
    if index == -1:
        print(
            f"Не удалось извлечь рифмующуюся часть для слова: {word_with_stress}",
            file=sys.stderr,
        )
        return ""

    word_clean = word_with_stress.replace("+", "")
    return word_clean[index:].lower()


def main():
    args = parse_args()
    input_path = Path(args.input)
    groups_output = Path(args.groups_output)
    missing_output = Path(args.missing_output)
    groups_output.parent.mkdir(parents=True, exist_ok=True)
    missing_output.parent.mkdir(parents=True, exist_ok=True)

    ru_accent = RUAccent()
    ru_accent.load(omograph_model_size="turbo", use_dictionary=True)

    with input_path.open("r", encoding="utf-8") as file:
        words = [line.strip() for line in file if line.strip()]

    rhyme_groups = defaultdict(list)
    unprocessed_words = []
    for word in words:
        key = word.lower()
        stressed_word = ru_accent.process_all(key)
        if not stressed_word or stressed_word == key:
            print(f"Не удалось определить ударение для слова: {word}", file=sys.stderr)
            unprocessed_words.append(word)
            continue

        rhyme_part = get_rhyme_part(stressed_word)
        if rhyme_part:
            rhyme_groups[rhyme_part].append(word)
        else:
            unprocessed_words.append(word)

    with groups_output.open("w", encoding="utf-8") as file:
        for rhyme, word_list in rhyme_groups.items():
            file.write(f"Рифма ({rhyme}):\n")
            file.write(", ".join(word_list) + "\n\n")

    with missing_output.open("w", encoding="utf-8") as file:
        for word in unprocessed_words:
            file.write(f"{word}\n")

    print(f"Saved RU rhyme groups: {len(rhyme_groups)} -> {groups_output}")
    print(f"Saved unresolved words: {len(unprocessed_words)} -> {missing_output}")


if __name__ == "__main__":
    main()
