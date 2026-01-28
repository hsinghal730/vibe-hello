#!/usr/bin/env python3
"""
Simple hello program.

Usage examples:
  python hello.py --name Alice
  python hello.py
"""

import argparse

VERSION = "1.0.0"


def prompt_for_name(prompt_text):
    while True:
        reply = input(prompt_text).strip()
        if reply:
            return reply


def main():
    parser = argparse.ArgumentParser(description="Say hello.")
    parser.add_argument("--name", help="Name to greet")
    parser.add_argument(
        "--prompt",
        nargs="?",
        const="what's your name ",
        help="Prompt interactively (optionally override prompt text)",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = parser.parse_args()

    if args.name and args.prompt is None:
        print(f"Hello, {args.name}!")
        return

    try:
        prompt_text = args.prompt if args.prompt is not None else "what's your name "
        name = prompt_for_name(prompt_text)
    except KeyboardInterrupt:
        print("\nExiting. Goodbye!")
        return

    print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
