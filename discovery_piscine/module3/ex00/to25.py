#!/usr/bin/env python3

userinput = int(input("Enter a number less than 25: "))

if userinput > 25:
    print("error")
else:
    while userinput <= 25:
        print(f"inside, my variable holds: {userinput}")
        userinput += 1
