import sys
sys.stdin = open("input.txt")

T = int(input())

for tc in range(1, T+1):
    a, b = map(int, input().split())
    c = [list(map(int, input().split())) for _ in range(a)]
    available = 0

    for i in range(a):
        count = 0
        for j in range(a):
            if c[i][j] == 1:
                count += 1
            else:
                if count == b:
                    available += 1
                count = 0
        if count == b:
            available += 1
    for j in range(a):
        count = 0
        for i in range(a):
            if c[i][j] == 1:
                count += 1
            else:
                if count == b:
                    available += 1
                count = 0        
        if count == b:
            available += 1

    print(f'#{tc} {available}')


# 빈칸이 1, 정확히 빈칸의 수 = k와 일치해야 카운트