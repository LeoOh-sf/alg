import sys
sys.stdin = open("Untitled-1.txt")

# for tc in range(1, T+1):
#     N = int(input())
#     arr = [list(map(int, input().split())) for _ in range(N)]
#     di = [0, 1, 0, -1]
#     dj = [1, 0, -1, 0]
#     fi = []
#     fj = []
#     tot = 0

#     for i in range(N):
#         for j in range(N):
#             s = arr[i][j]
#             for di, dj in [[0,1], [1,0], [0,-1], [-1,0]]:
#                     ei, ej = i+di, j+dj
#                     if 0 <= ei < N and 0 <= ej < N:
#                         s += arr[ei][ej]
#             if tot < s:
#                 tot = s
#                 fi = i
#                 fj = j

#     print(f'#{tc} {tot} {fi} {fj}')

# T = int(input())
# for tc in range (1, T+1):
#     N, M = map(int, input().split())
#     arr = [list(map(int, input().split())) for _ in range (N)]
#     tot = 0
#     for i in range(N):
#         for j in range(N):
#             fly = 0
#             for x in range(i, i+M):
#                 for y in range(j, j+M):
#                     if 0 <= x < N and 0 <= y < N:
#                         fly += arr[x][y]
#                 tot = max(tot, fly)

#     print(f'#{tc} {tot}')