# 숫자를 문자열로 받는 외계행성이 있고
# 문자열을 받아 오름차순 정렬 출력 프로그램을 작성하자
# ZRO ONE TWO THR FOR FIV SIX SVN EGT NIN

import sys
sys.stdin = open("input.txt")

strings = ['ZRO', 'ONE', 'TWO', 'THR', 'FOR', 'FIV', 'SIX', 'SVN', 'EGT', 'NIN']
ranking = {'ZRO': 0, 'ONE': 1, 'TWO': 2, 'THR': 3, 'FOR': 4, 'FIV': 5, 'SIX': 6, 'SVN': 7, 'EGT': 8, 'NIN': 9}
N = int(input())
for _ in range(N):
    a, b = input().split()
    d = list(input().split())
    c = int(b)

    for words in range(c):
        sorted_strings = sorted(d, key=ranking.__getitem__)

    print(f'{a} {sorted_strings}')
