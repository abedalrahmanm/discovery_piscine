#!/usr/bin/env python3

import math

userinput = input("Enter a number: ")

try:
    print(int(userinput))
except ValueError:
    try:
        print(math.ceil(float(userinput)))
    except ValueError:
        print("Not a number")
