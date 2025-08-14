import sys
sys.stdin = open("Untitled-1.txt")

T = int(input())

for tc in range(1, T+1):
    K, N, m = map(int, input().split())
    M = list(map(int, input().split())) 

    chargers = [0] * (N + 1) 
    current_pos = 0
    charge_count = 0

    for station in M:
        chargers[station] = 1

    while current_pos + K < N:
        next_charger = -1
        for i in range(current_pos + K, current_pos, -1):
            if chargers[i] == 1:
                next_charger = i
                break
        if next_charger == -1:
           charge_count = 0
           break
        
        current_pos = next_charger
        charge_count += 1
    print(f'#{tc} {charge_count}')