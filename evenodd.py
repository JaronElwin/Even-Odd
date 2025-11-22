import sys

if len(sys.argv) != 2:
    print("Usage: python odd_even.py <number>")
    sys.exit(1)

num = int(sys.argv[1])

if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")
