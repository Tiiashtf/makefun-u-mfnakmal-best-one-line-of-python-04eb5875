"""Write one line of Python that names tonight's Moon phase to /output/entry.txt.

The line is the entry: it turns today's date into a Moon phase with one
subtraction. The synodic month is 29.53059 days; the +1 calibrates the
date-only count against the reference new moon of 6 Jan 2000, checked
against known new and full moons (e.g. the 21 Aug 2017 eclipse new moon,
the 31 Jan 2018 full moon, the 4 Dec 2025 full moon).
"""
import os

LINE = "print((lambda D:['New Moon','Waxing Crescent','First Quarter','Waxing Gibbous','Full Moon','Waning Gibbous','Last Quarter','Waning Crescent'][int((((D.today()-D(2000,1,6)).days+1)%29.53059)/29.53059*8)%8])(__import__('datetime').date))"

# The gate allows 1-500 characters of UTF-8 text; the line must also run as
# written, so verify both before writing it out.
assert 1 <= len(LINE.encode("utf-8")) <= 500, "entry line out of gate bounds"
compile(LINE, "<entry>", "exec")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
