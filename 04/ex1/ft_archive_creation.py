import sys
import typing


def read_file(filename: str) -> typing.IO | None:
    file: typing.IO | None = None
    try:
        file = open(filename)
    except OSError as e:
        print(f"Error opening file '{filename}': {e}", file=sys.stderr)
    return file


def display_content(content: str) -> None:
    print("---")
    print(content.rstrip("\n"))
    print("---")


def transform_content(content: str) -> str:
    lines: list = content.splitlines()
    new_lines: list = [line + "#" for line in lines]
    return "\n".join(new_lines) + "\n"


def save_to_file(filename: str, content: str) -> None:
    print(f"Saving data to '{filename}'")
    file: typing.IO | None = None
    try:
        file = open(filename, "w")
        file.write(content)
        print(f"Data saved in file '{filename}'.")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}", file=sys.stderr)
    finally:
        if file is not None:
            file.close()


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    filename: str = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    file: typing.IO | None = read_file(filename)
    if file is None:
        return

    content: str = file.read()
    file.close()

    display_content(content)
    print(f"File '{filename}' closed.")

    print("Transform data:")
    new_content: str = transform_content(content)
    display_content(new_content)

    new_filename: str = input("Enter new file name (or empty): ")
    if not new_filename:
        print("Not saving data.")
        return

    save_to_file(new_filename, new_content)


if __name__ == "__main__":
    main()
