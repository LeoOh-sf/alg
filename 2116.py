N, M, L = map(int, input().split())
cnt = 0
arr = [0] * (N+1)
cur = 1
arr[cur] = 1

while arr[cur] < M:
    if arr[cur] % 2 == 1:
        next_p = ((cur-1+L)%N) + 1
    elif arr[cur] % 2 == 0:
        next_p = ((cur-1-L)%N) + 1
    else:
        break
    arr[next_p] += 1
    cnt += 1
    cur = next_p

print(cnt)
# 누군가 공을 M 번 받으면 게임이 종료 
# 공은 맨 처음에 1번에게 가고
# 공을 받은 횟수가 홀수 = L 번 시계방향에 던짐
# 공을 받은 횟수가 짝수 = L 번 시계반대방향에 던짐
# 공은 맨 처음을 포함해서 받는 시점마다 공을 던진 횟수가 증가함
# 공을 총 몇번 던지는지 탐색함