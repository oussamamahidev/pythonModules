import sys
import typing


def read_file(filename: str) -> str:
    print(f"Accessing file '{filename}'")

    file: typing.IO
    try:
        file = open(filename)
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        sys.stderr.flush()
        return ""

    content: str = file.read()
    file.close()

    print("---")
    print(content, end="")
    print("\n---")
    print(f"File '{filename}' closed.")
    return content


def transform_content(content: str) -> str:
    lines: list = content.splitlines()
    new_lines: list = [line + "#" for line in lines]
    return "\n".join(new_lines)


def save_file(filename: str, content: str) -> bool:
    print(f"Saving data to '{filename}'")
    file: typing.IO
    try:
        file = open(filename, "w")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        sys.stderr.flush()
        return False
    file.write(content)
    file.close()
    print(f"Data saved in file '{filename}'.")
    return True


def get_input(prompt: str) -> str:
    sys.stdout.write(prompt)
    sys.stdout.flush()
    dest: str = sys.stdin.readline().rstrip("\n")
    return dest


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")

    content: str = read_file(sys.argv[1])
    if not content:
        return

    print("Transform data:")
    new_content: str = transform_content(content)
    print("---")
    print(new_content)
    print("---")

    dest: str = get_input("Enter new file name (or empty): ")
    if not dest:
        print("Not saving data.")
    else:
        success: bool = save_file(dest, new_content)
        if not success:
            print("Data not saved.")


if __name__ == "__main__":
    main()
