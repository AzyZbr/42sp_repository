import sys
import typing


def read_file(filename: str) -> str:
    file: typing.IO[str]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file = open(filename, "r")
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")
        return ""

    try:
        content = file.read()
        print("---")
        print(content, end="")
        print("---")
    finally:
        file.close()
        print(f"File '{filename}' closed.")

    return content


def transform_data(content: str) -> str:
    new_content = ""
    index = 0

    while index < len(content):
        if content[index] == "\n":
            new_content += "#\n"
        else:
            new_content += content[index]

        index += 1

    if len(content) > 0 and content[len(content) - 1] != "\n":
        new_content += "#"

    return new_content


def save_file(filename: str, content: str) -> None:
    file: typing.IO[str]

    print(f"Saving data to '{filename}'")

    try:
        file = open(filename, "w")
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")

    try:
        file.write(content)
    finally:
        file.close()

    print(f"Data saved in file '{filename}'.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    content = read_file(sys.argv[1])

    if content == "":
        return

    transformed = transform_data(content)

    print("Transform data:")
    print("---")
    print(transformed, end="")
    print("---")

    filename = input("Enter new file name (or empty): ")

    if filename == "":
        print("Not saving data.")
        return

    save_file(filename, transformed)


if __name__ == "__main__":
    main()
