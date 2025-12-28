#!/usr/bin/env python3

import argparse
import sys
from src.summarizer import summarize_meeting


def main():
    parser = argparse.ArgumentParser(
        description="Summarize meeting transcript using OpenAI"
    )
    parser.add_argument(
        "file",
        help="Path to meeting transcript (.txt file)"
    )

    args = parser.parse_args()

    try:
        summary = summarize_meeting(args.file)
        print("\n Meeting Summary:\n")
        print(summary)
    except Exception as e:
        print(f" Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
