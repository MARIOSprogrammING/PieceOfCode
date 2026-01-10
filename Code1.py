
## My operating system cleared
## del Keyword
#  ---

import time
import os

## The path
pathing = "/home/l0ad1ng/.DATAclean"

## Declaration
files_andF = os.open(pathing, os.O_DIRECTORY)
files_andFI = os.open(pathing, os.O_DIRECTORY)
files_andFIL = os.open(pathing, os.O_DIRECTORY)
files_andFILE = os.open(pathing, os.O_DIRECTORY)
files_andFILES = os.open(pathing, os.O_DIRECTORY)

## Start
for iLoop in range(5):
    while True:
        ##del
        try:
            del(files_andF)
            del(files_andFI)
            del(files_andFIL)
            del(files_andFILE)
            del(files_andFILES)
            
            ## Errored
            del(files_ALL)
        except:
            ## Explanation
            print("Everything clean now. Files deleted.")
            print()
            break
    ## Done
    print("Breaking the loop, DONΕ.")
    break
    
        

            

        