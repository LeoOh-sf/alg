N = int(input())
ans = int(input())
snail = [[0] * N for _ in range(N)]
i, j = ((N//2), (N//2))
value = 1
snail[i][j] = value
di = [-1, 0, 1, 0]  
dj = [0, 1, 0, -1]  
dir = 0
step = 1
ai, aj = i, j

if ans == 1:
    ai, aj = i, j

while value < N * N:   
    for _ in range (2):
        for _ in range(step):
            if value == N * N:
                break
            i += di[dir]
            j += dj[dir]
            value += 1
            snail[i][j] = value
            if value == ans:
                ai, aj = i, j
        dir = (dir + 1) % 4
        if value == N * N:
            break
    step += 1

for row in snail:
    print(*row)
print(ai+1, aj+1)