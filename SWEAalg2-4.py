import sys
sys.stdin = open("Untitled-1.txt")

T = int(input())

for _ in range(T):
    N = int(input())
    num = 5001
    station = [0] * num
    for _ in range(N):
        a, b = map(int, input().split())
        for s in range(a, b+1):
            station[s] += 1
        
    p = int(input())
    total = []
    for _ in range(p):
        idx = int(input())
        total.append(str(station[idx]))
    print(f'#{T} {" ".join(total)}')