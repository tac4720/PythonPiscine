import sys


def main():
    """Print words longer than the given length."""
    args = sys.argv

    try:
        assert len(args) == 3, "the arguments are bad"
        n = int(args[2])
    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")
        return

    words = args[1].split()
    results = [word for word in filter(lambda x: len(x) > n, words)]
    print(results)


if __name__ == "__main__":
    main()
