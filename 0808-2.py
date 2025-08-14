# N*N 사이즈의 마을에 펒진 바이러스를 십자 모양 폭탄으로 가장 많이 잡는 좌표를 찾는 문제

import sys
sys.stdin = open("input.txt")

T = int(input()) #total test case

for tc in range(1, T+1):
    N, P = map(int, input().split())  #a = 가로 세로 마을 사이즈, b = 폭탄의 최대 한 방향 거리
    village = [list(map(int, input().split())) for _ in range(N)]
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    tot_vir = 0

    for i in range(N):
        for j in range(N):
            current = village[i][j] #village의 시작 좌표를 기준으로

            for dx, dy in dirs:
                for step in range(1, P + 1):
                    ci = i + dx * step   #i+di와
                    cj = j + dy * step   #j+dj의
                    if 0 <= ci < N and 0 <= cj < N:
                        current += village[ci][cj] # 바이러스가 죽은양 확인
                    else:
                        break
            if current > tot_vir: #현재 위치 사살 바이러스 양이 > tot_vir면
                tot_vir = current

    print(f'#{tc} {tot_vir}')




