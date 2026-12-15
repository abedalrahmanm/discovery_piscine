#!/usr/bin/env python3
x = int(input("enter a number: "))
y = int(input("enter a number: "))
result = x*y
if result < 0 :
	print(f"{x}x{y}={result}\n result is neg")
elif result > 0:
	print(f"{x}x{y}={result}\n result is pos")
else:
	print(f"{x}x{y}={result}\n both neg and pos")
