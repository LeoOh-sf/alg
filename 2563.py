# 가로 세로 100 * 100 짜리 도화지
# 입력값 주어지는 것은 색종이 몇 장인지, 색종이들의 왼쪽 아래 좌표
# 출력값 도화지에 붙여진 색종이들의 면적

# 흰색을 0 검은색을 1로 구분하여 총합을 구한다

import sys
sys.stdin = open("input.txt")

N = int(input())
for _ in range(N):
    white = [[0] * 100 for _ in range(100)]
               
for _ in range (N):
    x, y = map(int, input().split())
    for i in range (x, x+10):
           for j in range (y, y+10):
            white[i][j] = 1

colored= 0
for x in range (100):
    for y in range(100):
        if white[x][y] == 1:
            colored +=1

print(colored)

# 색종이 총 몇장 붙이는지 입력 받아야지
# 색종이를 붙일 흰 도화지 크기가 얼마인지 알려주고
# 색종이 장 수 만큼 도화지에 붙여야지
# 색종이 붙이는 왼쪽 하단 기준점 입력 받고
# 붙이는 기준점 기준으로 가로축 좌표 확장해주고
# 이번엔 세로축 늘려주고
# 색종이 붙은 부분들 표시해줘야겠다
# 이제 붙은 부분 1로 표시해서 카운트해야지
# 도화지 가로 길이
# 도화지 세로 길이
# 만약에 도화지에 색칠 된 부분을 탐색하면
# 카운트 1 늘려주고
# 색칠된 면적 총합 출력