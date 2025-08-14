import sys
# sys.stdin = open("Untitled-1.txt")
# sys.stdout = open("output.txt", "w")

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    lst = [2, 3, 5, 7, 11]
    count = [0] * 5

    for i, p in enumerate(lst):
        while N % p == 0:
            count[i] += 1
            N //= p

    print(f'#{tc} {count[0]} {count[1]} {count[2]} {count[3]} {count[4]}')