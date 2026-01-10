


## I am none
## None Keyword
#  ----

import time
import types

## Declare
IamNone = None
listType = [int, float, str, list, tuple, set, dict]

## None int
try: 
    listType[1].hex(None)
except TypeError as Error:
    print()
    print(Error)
    print("There is None")
    print()

## None float
try: 
    listType[2].isdigit(None)
except TypeError as Error:
    print()
    print(Error)
    print("There is None")
    print()

## None str
try:
    listType[3].clear(None)
except TypeError as Error:
    print()
    print(Error)
    print("There is None")
    print()


## Same None
for index in range(3,7):
    try:
        print(index-2, ', ', "Had an Error" )
        print(str(listType[index]) +  '-' + 'None')
        listType[index] - None
    except TypeError:
        print("ERROR OCCURED!" )
        print()
        
        
## Types Done None
for jump in types.__all__:
    jump = None
    break
print(None)