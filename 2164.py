from collections import deque
dq = deque()

N = int(input())
card = deque(range(1, N+1))
#card = deque([i for i in range (1, N+1)])

while len(card) >= 2:
    card.popleft()
    card.append(card.popleft())

print(card[0])