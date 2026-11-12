import sys
import typing


def read_file(filename: str) -> None:
    file: typing.IO[str]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}")

    try:
        file = open(filename, "r")
    except OSError as error:
        print(f"Error opening file '{filename}: {error}")
        return

    try:
        content = file.read()
        print("---")
        print(content, end="")
        print("---")
    finally:
        file.close()
        print(f"File '{filename} closed.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    read_file(sys.argv[1])


if __name__ == "__main__":
    main()
