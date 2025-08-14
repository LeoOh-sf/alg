# N, M = map(int, input().split())
# arr =[input().strip() for _ in range (N)]
# direction = [(-1, 0), (0,-1), (1, 0), (0, 1)]
# colored = 0
# min_chess = 0, 0

# for i in range (N):
#     for j in range (M):
#         curr = arr[i][j]
#         for di, dj in direction:
#             ni, nj = i + di, j + dj
#             if 0 <= ni < N and 0 <= nj < M:
#                 if curr == arr[ni][nj]:
#                     colored += 1

# print(colored)

N, M = map(int, input().split())
arr =[input().strip() for _ in range (N)]
ans = 64

for r in range(N-7):
    for c in range(M-7):
        mis_w = 0
        mis_b = 0

        for i in range (8):
            for j in range (8):
                curr = arr[r+i][c+j]
                if (i+j) % 2 == 0:
                    if curr != 'W': 
                        mis_w += 1
                    if curr != 'B':
                        mis_b += 1
                else:
                    if curr != 'B':
                        mis_w += 1
                    if curr != 'W':
                        mis_b += 1

print(min(ans, mis_b, mis_w))