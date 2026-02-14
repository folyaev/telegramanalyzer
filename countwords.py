import argparse
import json
import re
from collections import Counter
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Count most frequent words.")
    parser.add_argument(
        "--input",
        default="data/output/output_author_messages.json",
        help="Path to filtered messages JSON.",
    )
    parser.add_argument(
        "--words-output",
        default="data/output/words_list.txt",
        help="Path to save words list.",
    )
    parser.add_argument(
        "--json-output",
        default="data/output/popular_words_300000.json",
        help="Path to save top words with counts in JSON.",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=300000,
        help="Number of most common words to keep.",
    )
    parser.add_argument(
        "--min-len",
        type=int,
        default=3,
        help="Minimum word length to keep (inclusive).",
    )
    return parser.parse_args()


def extract_message_text(message):
    text = message.get("text")
    if isinstance(text, str):
        return [text]
    if isinstance(text, list):
        parts = []
        for text_part in text:
            if isinstance(text_part, dict) and "text" in text_part:
                parts.append(str(text_part["text"]))
            elif isinstance(text_part, str):
                parts.append(text_part)
        return parts
    return []


def main():
    args = parse_args()
    input_path = Path(args.input)
    words_output = Path(args.words_output)
    json_output = Path(args.json_output)
    words_output.parent.mkdir(parents=True, exist_ok=True)
    json_output.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    all_text = []
    for message in data.get("filtered_messages", []):
        all_text.extend(extract_message_text(message))

    words = re.findall(r"\b\w+\b", " ".join(all_text).lower())
    filtered_words = [word for word in words if len(word) >= args.min_len]
    word_counts = Counter(filtered_words)
    top_words = word_counts.most_common(args.top)

    with json_output.open("w", encoding="utf-8") as file:
        json.dump(dict(top_words), file, ensure_ascii=False, indent=4)

    with words_output.open("w", encoding="utf-8") as file:
        for word, _count in top_words:
            file.write(f"{word}\n")

    print(f"Saved {len(top_words)} words to: {json_output}")
    print(f"Saved words list to: {words_output}")


if __name__ == "__main__":
    main()
