# N * N 크기의 달팽이
# 한 칸씩 이동할 때 마다 좌표 값이 1씩 커짐
# 방향은 시계방향이 디폴트
# +1 씩 이동하다가 i,j == n 하면 이동 방향 변경
import sys
sys.stdin = open("input.txt")

T = int(input())

for tc in range(1, T+1):
    N = tc
    snail = [[0] * N for _ in range(N)]
    i, j = (0, 0)
    value = 1
    di = [0, 1, 0, -1]  
    dj = [1, 0, -1, 0]  
    dir = 0

    while value < N ** 2 + 1:   
        snail[i][j] = value
        value += 1
        x = i + di[dir]
        y = j + dj[dir]
        if 0 <= x < N and 0 <= y < N and snail[x][y] == 0:
            i, j = x, y
        else: 
            dir = (dir + 1) % 4
            i += di[dir]
            j += dj[dir]
    print(f'#{tc}')
    for row in snail:
        print(*row)

