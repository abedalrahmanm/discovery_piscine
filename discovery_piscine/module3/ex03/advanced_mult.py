#!/usr/bin/env python3

i = 0

while i < 11:
    print(f"table of {i}:", end=" ")

    j = 0
    while j < 11:
        print(f"{i*j}", end=" ")
        j += 1

    print()
    i += 1
