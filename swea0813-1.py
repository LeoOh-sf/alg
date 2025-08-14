import sys
sys.stdin = open('input1.txt')

T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    cnt = 0
    while N != 1:
        if N % 2 == 0:
            N = N / 2
            cnt += 1
        elif N % 2 == 1:
            N = N * 3 + 1
            cnt += 1
        else:
            break
    print(f'#{tc} {cnt}')
