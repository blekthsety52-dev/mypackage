"""Command-line interface for mypackage."""

from __future__ import annotations

import argparse

from mypackage.core import add, greet


def main() -> None:
    """Entry point for the ``mypackage`` console script."""
    parser = argparse.ArgumentParser(
        prog="mypackage",
        description="A sample Python package with a CLI.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    greet_parser = subparsers.add_parser("greet", help="Print a greeting")
    greet_parser.add_argument("name", help="Name to greet")

    add_parser = subparsers.add_parser("add", help="Add two integers")
    add_parser.add_argument("a", type=int, help="First integer")
    add_parser.add_argument("b", type=int, help="Second integer")

    args = parser.parse_args()

    if args.command == "greet":
        print(greet(args.name))
    elif args.command == "add":
        print(add(args.a, args.b))