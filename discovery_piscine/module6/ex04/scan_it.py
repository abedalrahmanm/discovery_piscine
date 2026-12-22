#!/usr/bin/env python3

import sys 
import re

if len(sys.argv) == 3:
	print(len(re.findall(rf"\b{sys.argv[1]}\b",sys.argv[2])))
else:
	print("nono")
