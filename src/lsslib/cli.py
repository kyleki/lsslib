import argparse
import sys
from .core import list_sequences

def main():
    parser = argparse.ArgumentParser(description="ls -1 for sequences.")
    parser.add_argument("path", nargs="?", default=".", help="Directory to scan")
    args = parser.parse_args()

    try:
        for line in list_sequences(args.path):
            print(line)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)