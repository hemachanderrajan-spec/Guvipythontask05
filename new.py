# to extract the year,month and day from a datetime object.

from datetime import datetime
dt = datetime.now()
extract_date = lambda d: (d.year, d.month, d.day)
year, month, day = extract_date(dt)
print("year", year)
print("month", month)
print("day", day)
