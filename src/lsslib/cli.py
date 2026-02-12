import argparse
import sys
from typing import Dict, List
from .core import list_sequences

def main() -> None:
    parser = argparse.ArgumentParser(description="lss: multi-path sequence listing")
    parser.add_argument("paths", nargs="*", default=["."], help="Directories to scan")
    args: argparse.Namespace = parser.parse_args()

    # Get annotated results from the core library
    data: Dict[str, List[str]] = list_sequences(args.paths)

    show_headers: bool = len(data) > 1

    for path, files in data.items():
        if show_headers:
            print(f"{path}:")

        for f in files:
            indent: str = "  " if show_headers else ""
            print(f"{indent}{f}")

        if show_headers:
            print("")

if __name__ == "__main__":
    main()