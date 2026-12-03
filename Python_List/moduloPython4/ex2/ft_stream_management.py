import sys
import typing


def read_file(filename: str) -> str:
    file: typing.IO[str]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file = open(filename, "r")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {error}\n"
        )
        sys.stderr.flush()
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


def get_filename() -> str:
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()

    filename = sys.stdin.readline()

    if len(filename) > 0 and filename[len(filename) - 1] == "\n":
        filename = filename[:len(filename) - 1]

    return filename


def save_file(filename: str, content: str) -> bool:
    file: typing.IO[str]

    print(f"Saving data to '{filename}'")

    try:
        file = open(filename, "w")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {error}\n"
        )
        sys.stderr.flush()
        return False

    try:
        file.write(content)
    finally:
        file.close()

    return True


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    content = read_file(sys.argv[1])

    if content == "":
        return

    transformed = transform_data(content)

    print("Transform data:")
    print("---")
    print(transformed, end="")
    print("---")

    filename = get_filename()

    if filename == "":
        print("Not saving data.")
        return

    if save_file(filename, transformed):
        print(f"Data saved in file '{filename}'.")
    else:
        print("Data not saved.")


if __name__ == "__main__":
    main()
