# N = int(input())
# snail = [[0] * N for _ in range(N)]
# i, j = (0, 0)
# value = 1
# di = [0, 1, 0, -1]  
# dj = [1, 0, -1, 0]  
# dir = 0

# while value < N ** 2 + 1:   
#     snail[i][j] = value
#     value += 1
#     x = i + di[dir]
#     y = j + dj[dir]
#     if 0 <= x < N and 0 <= y < N and snail[x][y] == 0:
#         i, j = x, y
#     else: 
#         dir = (dir + 1) % 4
#         i += di[dir]
#         j += dj[dir]

# for row in snail:
#     print(*row)

print(round(9/2))