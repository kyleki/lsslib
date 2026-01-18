import argparse
import sys
import os
from .core import list_sequences

def main():
    parser = argparse.ArgumentParser(description="lss: sequence listing tool for multiple paths")
    parser.add_argument("paths", nargs="*", default=["."], help="Directories to scan")
    args = parser.parse_args()

    show_header = len(args.paths) > 1

    for path in args.paths:
        if show_header:
            print(f"{path}:")

        try:
            results = list_sequences(path)
            for line in results:
                # Indent results if showing headers for clarity
                indent = "  " if show_header else ""
                print(f"{indent}{line}")

            # Add a newline between directories for readability
            if show_header:
                print("")

        except Exception as e:
            print(f"Error accessing '{path}': {e}", file=sys.stderr)

if __name__ == "__main__":
    main()