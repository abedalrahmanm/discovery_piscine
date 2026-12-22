#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
	print("none")
	sys.exit(0)

userinput = input("what was the parameter? ")

if userinput == sys.argv[1]:
	print("Good job!")
else:
	print("nope, sorry...")
