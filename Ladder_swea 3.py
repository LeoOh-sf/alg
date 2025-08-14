# 도착 위치 x=2가 되는 위치를 도착하는 출발점을 찾는 문제

# 좌표 이동은 값이 1인 좌표에서 1인 좌표로만 이동이 가능하다 값이 0인 모든 좌표로는 이동이 불가하다
# 기본 이동은 아래로 이동을 가정한다
# 아래로 이동 중, 왼쪽 혹은 오른쪽이 1의 값을 가지면 아래가 아닌 왼쪽/ 오른쪽 이동을 한다
#   한 번 좌우로 이동하면 방향을 고정하고 0인 값을 마주할 때 까지 이동한다

import sys
sys.stdin = open("input.txt")


for _ in range (10):
    tc = int(input())
    a = [list(map(int, input().split())) for _ in range (100)]
    for i in range(100):
        if a [99][i]  == 2:
            start = i
            break
    j, i = 99, start
    while j > 0:
        if i > 0 and a[j][i-1] == 1:
            while i > 0 and a[j][i-1] == 1:
                i -= 1      
        elif i < 99 and a[j][i+1] == 1:
            while i < 99 and a[j][i+1] == 1:
                i += 1
        j -= 1
    
    print(f'#{tc} {i}')