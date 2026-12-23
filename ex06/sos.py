import sys


def main():
    """takes a string as an argument and encodes it into Morse Code"""
    NESTED_MORSE = {" ": "/ ",
                    "A": ".- ",
                    "B": "-... ",
                    "C": "-.-. ",
                    "D": "-.. ",
                    "E": ". ",
                    "F": "..-. ",
                    "G": "--. ",
                    "H": ".... ",
                    "I": ".. ",
                    "J": ".--- ",
                    "K": "-.- ",
                    "L": ".-.. ",
                    "M": "-- ",
                    "N": "-. ",
                    "O": "--- ",
                    "P": ".--. ",
                    "Q": "--.- ",
                    "R": ".-. ",
                    "S": "... ",
                    "T": "- ",
                    "U": "..- ",
                    "V": "...- ",
                    "W": ".-- ",
                    "X": "-..- ",
                    "Y": "-.-- ",
                    "Z": "--.. ",
                    "0": "----- ",
                    "1": ".---- ",
                    "2": "..--- ",
                    "3": "...-- ",
                    "4": "....- ",
                    "5": "..... ",
                    "6": "-.... ",
                    "7": "--... ",
                    "8": "---.. ",
                    "9": "----. "
                    }

    args = sys.argv
    try:
        assert len(args) == 2 and all(
                c.upper() in NESTED_MORSE for c in args[1]
                ), "the arguments are bad"
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return

    result = "".join(NESTED_MORSE[c] for c in args[1].upper())
    print(result.rstrip())


if __name__ == "__main__":
    main()
