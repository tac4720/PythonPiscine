import sys

args = sys.argv

try:
    assert len(args) <= 2, "more than one argument is provided"

    if len(args) == 2:
        try:
            n = int(args[1])
        except ValueError:
            raise AssertionError("argument is not an integer")

        if (n % 2 == 0):
            print("I'm Even.")
        else:
            print("I'm Odd.")


except AssertionError as e:
    print(f"AssertionError: {e}")
