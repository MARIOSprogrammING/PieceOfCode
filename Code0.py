

## Code of time and change
## and Keyword
#  ---


## Imports
import time
import hashlib

## Declare
myHash = hashlib.new("sha512")
yourHash = hashlib.new("md5")

## Set 
myHash.update(b"My creation yours")
yourHash.update(b"Mine you about that")

## Value
myHex = myHash.hexdigest()
yourHex = yourHash.hexdigest()



## Correct
if(myHash and yourHash):
    if(0 and 0):
        print("passing")
    elif(myHex and 0):
        print("I the hash >> " + myHex )
    else:
        time.sleep(3)
        print(myHex)
        print("--")
    
## Correct
if(myHash and yourHash):
    if(0 and 0):
        print("passing")
    elif(yourHex and 1):
        time.sleep(2)
        print("You my hash >>", yourHex)
        print("--")
    else:
        print(myHex)

## The end
if(myHash and yourHash):
    if(1 and 1):
        time.sleep(1)
        print("My Hash not Your Hash.")
        print("**********************")
    

    
    