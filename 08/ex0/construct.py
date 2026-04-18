import sys
import site

env = sys.prefix
base = sys.base_prefix

if env == base:
    print("\nMATRIX STATUS: You're still plugged in")
    print("\nCurrent Python:", sys.executable)
    print("Virtual Environment: None detected")
    print("\nWARNING: You're in the global environment!")
    print("The machines can see everything you install.")
    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate  # On Unix")
    print(r"matrix_env\Scripts\activate    # On Windows")
    print("\nThen run this program again.")
else:
    print("\nMATRIX STATUS: Welcome to the construct")
    print("\nCurrent Python:", sys.executable)
    print("Virtual Environment:", env.split("/")[-1])
    print("Environment Path:", env)
    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.")
    print("\nPackage installation path:")
    paths = site.getsitepackages()
    for path in paths:
        if "site-packages" in path:
            print(path)
            break
