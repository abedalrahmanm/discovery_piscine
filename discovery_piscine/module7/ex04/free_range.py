#!/usr/bin/env python3

import sys

if(len(sys.argv) != 3):
    print("none")
elif int(sys.argv[1]) >= int(sys.argv[2]):
    print("first param should be smaller than second")
else:
    firstParam = int(sys.argv[1])
    secondParam = int(sys.argv[2])

    print(list(range(firstParam,secondParam+1)))