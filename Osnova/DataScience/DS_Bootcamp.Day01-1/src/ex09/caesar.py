import sys

def shift(s, n):
    new_s = ""
    for c in s:
        ascii_n = ord(c)
        if ascii_n >= 65 and ascii_n <= 90:
            new_s+=chr(65 + (ascii_n-65+n)%26)
        elif ascii_n >= 97 and ascii_n <= 122:
            new_s+=chr(97 + (ascii_n-97+n)%26)
        elif ascii_n >= 0 and ascii_n <= 127:
            new_s+=c
        else:
            raise ValueError("The script does not support your language yet")
    print(new_s)

def caesar(typ, s, n):
    if typ == 'encode':
        shift(s, n)
    elif typ == 'decode':
        shift(s, 26-n)
    else:
        print("unknown type {typ}")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 3:
        caesar(arguments[0], arguments[1], int(arguments[2]))
    