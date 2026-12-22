#!/usr/bin/env python3
import sys

userinput = input("what was the parameter? ")

if len(sys.argv) == 2 and userinput == sys.argv[1]:
	print("Good job!")
else:
	print("nope, sorry...")
