import time, datetime

dt_now = datetime.datetime.now()
timestamp = dt_now.timestamp()

print(f"Seconds since January 1, 1970: {timestamp} or {timestamp:.2e} in scientific notation")
print(dt_now.strftime("%B %d %Y"))
