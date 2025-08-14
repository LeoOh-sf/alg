# 격자 N * M 크기의 상하좌우 K의 위력을 가진 폭탄을 터트림
# 벽은 #이고 @은 폭탄 -은 빈칸 -> 빈칸은 폭발의 범위가 닿고 벽은 닿지 않음
# 빈칸에 폭발의 범위가 닿는다면 %를 채워준다

import sys
sys.stdin = open("input.txt")

T = int(input())

for tc in range(1, T+1):
    N, M = map(int, input().split())
    K = int(input())
    space = [list(input().strip()) for _ in range(N)]
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for i in range(N):
        for j in range(M):

            for dx, dy in dirs:
                for step in range(1, K + 1):
                    ci = i + dx * step
                    cj = j + dy * step

                    if not (0 <= ci < N and 0 <= cj < M):
                        break
                    elif space[ci][cj] == '#':
                        pass

                    if space[ci][cj] == '-':
                        space[ci][cj] = '%'

    for row in space:
        print(f'#{tc} "".join(row)')
