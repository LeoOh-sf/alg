import sys
sys.stdin = open("input.txt")

rest = []    

for _ in range(10):
    a = int(input())
    b = a % 42
    rest.append(b)
    c = len(set(rest))

print(c)
