import argparse
import json
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Filter Telegram export messages by author name."
    )
    parser.add_argument(
        "--input",
        default="data/input/result.json",
        help="Path to Telegram export JSON file.",
    )
    parser.add_argument(
        "--output",
        default="data/output/output_author_messages.json",
        help="Path to write filtered messages JSON.",
    )
    parser.add_argument(
        "--author",
        default="Ванчо",
        help="Author name to keep from messages.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    filtered_messages = []
    for chat in data.get("chats", {}).get("list", []):
        for message in chat.get("messages", []):
            if message.get("from") == args.author:
                filtered_messages.append(message)

    result = {"filtered_messages": filtered_messages}
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    print(f"Saved {len(filtered_messages)} messages to: {output_path}")


if __name__ == "__main__":
    main()
