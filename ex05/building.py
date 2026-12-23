import sys


def main():
    """displays the sums of its upper-case characters, lower-case characters,
    punctuation characters, digits, and spaces."""
    args = sys.argv
    try:
        assert len(args) <= 2, "more than one argument is provided"
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return

    if len(args) == 1 or args[1] == "":
        print("What is the text to count?")
        text = sys.stdin.readline()
    else:
        text = args[1]

    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    punctuation = sum("!" <= c <= "~" and not c.isalnum() for c in text)
    space = sum(c.isspace() for c in text)
    digit = sum(c.isdigit() for c in text)

    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{space} spaces")
    print(f"{digit} digits")


if __name__ == "__main__":
    main()
