import sys
sys.stdin = open("Untitled-1.txt")
# sys.stdout = open("output.txt", "w")

T = int(input())

for tc in range(T):
    N = int(input())
    line = str(input())
    total = 0
    max_total = 0

    for i in line:
        if i == "1":
            total += 1
            if max_total < total:
                max_total = total
        if i == "0":
            if max_total < total:
                max_total = total
            total = 0
    print(f'#{tc+1} {max_total}')