#!/usr/bin/python3
def uppercase(str):
    for c in str:
        ch = chr(ord(c) - 32) if 97 <= ord(c) <= 122 else c
        print("{}".format(ch), end="")
    print()
