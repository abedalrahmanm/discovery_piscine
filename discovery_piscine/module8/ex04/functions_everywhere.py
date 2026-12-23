#!/usr/bin/env python3

import  sys 

if len(sys.argv) == 1:
    print("none")
    sys.exit()

def shrink(param):
    print(param[:9])

def enlarg():
    print(param.ljust(8,"z"))
    

for i in sys.argv[1::]:
    if len(i) == 8:
        print(i)
    elif len(i) > 8:
        print()
