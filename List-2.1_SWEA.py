import sys
sys.stdin = open("Untitled-1.txt")

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    delta = [0] * (N + 1)
    customer_pay = list(map(int, input().split()))
    p = int(input())

    for _ in range(p):
        start, end, cost = map(int, input().split())
    # 변화량
        delta[start] += cost
        delta[end+1] -= cost
    # delta 배열 작성 과정
    current_delta = 0
    for i in range(N):
        current_delta += delta[i]
        customer_pay[i] += current_delta
    # delta 배열을 청구서에 적용

    print(f'#{tc} {" ".join(map(str, customer_pay))}')
