#!/usr/bin/env python3
import sys

userinput = input("what was the parameter? ")
if len(sys.argv) != 2:
	print("none")
elif userinput == sys.argv[1]:
	print("Good job!")
else:
	print("nope, sorry...")
