#!/usr/bin/env python3
mylist = [2, 8, 9, 48, 8, 22, -12, 2]
templist=[]
print(f"original list {mylist}")
for i in mylist:
	if i > 5:
		templist.append(i+2)
print(f"new list {templist}")
