import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    args = sys.argv
    len = len(args)
    print(f"Program name : {args[0]}")
    if len == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len - 1}")
        j = 1
        for i in args[1:]:
            print(f"Argument {j} : {i}")
            j += 1
    print(f"Total arguments: {len}")
