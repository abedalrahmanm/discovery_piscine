#!/usr/bin/env python3

def greetings(param = "noble stranger"):
    if not isinstance(param, str):
        print("Error! It was not a name.")
    else:    
        print(f"hello, {param}")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)