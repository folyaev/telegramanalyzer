import argparse
import sys
from collections import defaultdict
from pathlib import Path

import pronouncing


def parse_args():
    parser = argparse.ArgumentParser(description="Group English words by rhyme.")
    parser.add_argument(
        "--input",
        default="data/output/english_words.txt",
        help="Path to English words list.",
    )
    parser.add_argument(
        "--groups-output",
        default="data/output/english_rhyme_groups.txt",
        help="Path to save rhyme groups.",
    )
    parser.add_argument(
        "--missing-output",
        default="data/output/en_no_rhymes.txt",
        help="Path to save words without pronunciation/rhyme.",
    )
    return parser.parse_args()


def get_pronunciations(word):
    return pronouncing.phones_for_word(word)


def get_rhyme_part(phones):
    return pronouncing.rhyming_part(phones)


def main():
    args = parse_args()
    input_path = Path(args.input)
    groups_output = Path(args.groups_output)
    missing_output = Path(args.missing_output)
    groups_output.parent.mkdir(parents=True, exist_ok=True)
    missing_output.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as file:
        words = [line.strip().lower() for line in file if line.strip()]

    rhyme_groups = defaultdict(list)
    unprocessed_words = []
    for word in words:
        pronunciations = get_pronunciations(word)
        if not pronunciations:
            print(f"Не удалось получить транскрипцию для слова: {word}", file=sys.stderr)
            unprocessed_words.append(word)
            continue

        rhyme_part = get_rhyme_part(pronunciations[0])
        if rhyme_part:
            rhyme_groups[rhyme_part].append(word)
        else:
            print(f"Не удалось извлечь рифмующуюся часть для слова: {word}", file=sys.stderr)
            unprocessed_words.append(word)

    with groups_output.open("w", encoding="utf-8") as file:
        for rhyme, word_list in rhyme_groups.items():
            file.write(f"Рифма ({rhyme}):\n")
            file.write(", ".join(set(word_list)) + "\n\n")

    with missing_output.open("w", encoding="utf-8") as file:
        for word in unprocessed_words:
            file.write(f"{word}\n")

    print(f"Saved EN rhyme groups: {len(rhyme_groups)} -> {groups_output}")
    print(f"Saved unresolved words: {len(unprocessed_words)} -> {missing_output}")


if __name__ == "__main__":
    main()
