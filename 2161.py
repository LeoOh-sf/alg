N = int(input())
card = list(range(N, 0, -1))

while len(card) >= 2: # 카드가 2개 이상 있어야 2번 pop가능
    print(card.pop(), end = ' ') # 제일 뒤에 걸 뽑아서 출력
    num = card.pop() # 제일 뒤에 걸 
    card.insert(0, num) # 맨 뒤에 걸 제일 앞에 넣음

print(card[0])