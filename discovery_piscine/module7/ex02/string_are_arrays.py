#!/usr/bin/env python3

import sys
import re

if len(sys.argv) == 2:
    matches = re.findall(r"z", sys.argv[1])
    print("z" * len(matches))
