#!/usr/bin/env python3
import sys

if len(sys.argv) == 1:
	print("none")
	sys.exit(0)
print(f"parameters: {sys.argv}")

for i in sys.argv[1::]:
	print(f"{i}: {len(i)}")
