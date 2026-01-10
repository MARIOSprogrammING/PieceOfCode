

## Fron now
## from Keyword
#  ----

## Imports
from base64 import b64encode
from base64 import b64decode

from calendar import weekday
from calendar import month

## Use
monthOfTheYear = month(2000, 8)
weekOfMyDay = weekday(2000, 8, 8)

## Print and use
print("from the month\n" + monthOfTheYear + "\n\tencoded from\n\t" +\
      str(b64encode(monthOfTheYear.encode("utf-8"))))

print();print()

## Print and use
print("from the day ", weekOfMyDay , "\n\n\tdecoded\n\n" ,\
      str(b64decode(b64encode(str(weekOfMyDay).encode("utf-16")))))
