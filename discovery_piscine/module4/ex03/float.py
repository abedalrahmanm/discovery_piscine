#!/usr/bin/env python3
userinput = input("enter a number")
try:
	if int(userinput):
		print("it is an integer")
except: 
	try:
		if float(userinput):
			print("it is a float ")
	except:
		print("not a number")
