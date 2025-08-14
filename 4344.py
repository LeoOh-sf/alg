import sys
sys.stdin = open("input.txt")

T = int(input())

for _ in range(1, T+1):
    count = 0
    arr = list(map(int, input().split()))
    N = arr[0]
    scores = arr[1:]
    avg = float(sum(scores) / N)
    for score in scores:
        if score > avg:
            count += 1
    result = (count/ N) *100

    print(N, scores)
    print(avg)
    print(count)
    print(f'{result:.3f}%')

# 40.000%
# 57.143%
# 33.333%
# 66.667%
# 55.556%