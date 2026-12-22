#!/usr/bin/env python3
mylist = [2, 8, 9, 48, 8, 22, -12, 2]
templist=set()
print(f"original list {mylist}")
for i in set(mylist):
	if i > 5:
		templist.add(i+2)
print(f"new list {templist}")
