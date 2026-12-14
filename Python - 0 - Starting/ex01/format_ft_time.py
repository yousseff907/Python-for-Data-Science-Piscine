import time
import datetime

time_in_seconds = time.time()
now = datetime.datetime.now()

print(f"Seconds since January 1, 1970: {time_in_seconds:,.4f} or",
      f"{time_in_seconds:.2e} in scientific notation")
print(now.strftime("%b %d %Y"))
