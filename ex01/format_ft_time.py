import datetime


def main():
    dt_now = datetime.datetime.now()
    timestamp = dt_now.timestamp()

    print(f"Seconds since January 1, 1970: {timestamp:,.4f} "
          f"or {timestamp:.2e} in scientific notation")
    print(dt_now.strftime("%b %d %Y"))


if __name__ == "__main__":
    main()
