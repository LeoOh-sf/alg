import sys
sys.stdin = open("input.txt")

T = int(input())
intab = str.maketrans('bdpq', 'dbqp')

for tc in range (1, T+1):
    word = input().strip()
    gen = word.translate(intab)[::-1]

    print(f'#{tc} {gen}')