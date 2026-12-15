#!/usr/bin/env python3
userinput = int(input("enter a number less than 25: "))

if userinput > 25: print("error")
else:
	for i in range(userinput,26):
		print(f"inside, my varible hold:{i}")
 
