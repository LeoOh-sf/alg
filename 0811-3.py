import sys
sys.stdin = open("input.txt")

T = int(input())

for tc in range (1, T+1):
    word = [list(input().strip()) for _ in range(5)]
    leng = max(len(J) for J in  word)

    out = []
    for i in range(leng):
        for j in range(len(word)):
            if i < len(word[j]):
                out.append(word[j][i])

    print(f"#{tc} {''.join(out)}")



# T = int(input())

# for tc in range(1, T+1):
#     word = [list(input().strip()) for _ in range(5)]
#     max_len = max(len(row) for row in word)   # 가장 긴 열 길이

#     out = []
#     for i in range(max_len):                  # 열 인덱스
#         for j in range(len(word)):            # 행 인덱스(=5)
#             if i < len(word[j]):              # 그 칸이 존재하면만
#                 out.append(word[j][i])

#     print(f"#{tc} {''.join(out)}")
