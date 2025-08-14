import sys
sys.stdin = open("input.txt")


for tc in range(10):
    T = int(input())
    lst = [list(map(int, input().split())) for _ in range(100)]
    max_sum = 0
    diagnol_sum = diagnol_sum1 = 0

    for i in range (100):
        row_sum = sum(lst[i])
        column_sum = sum(lst[j][i] for j in range(100))
        max_sum = max(row_sum, column_sum, max_sum)

    diagnol_sum = sum(lst[i][i] for i in range(100))
    diagnol_sum1 = sum(lst[i][99-i] for i in range(100))
    a = max(diagnol_sum1, diagnol_sum, max_sum)
    print(f'#{T} {a}')


# import sys
# sys.stdin = open("input.txt")

# while True:
#     try:
#         tc = int(input())
#         lst = [list(map(int, input().split())) for _ in range(100)]
#         max_sum = 0

#         for i in range(100):
#             row_sum = sum(lst[i])
#             col_sum = sum(lst[j][i] for j in range(100))
#             max_sum = max(max_sum, row_sum, col_sum)


#         diag1 = sum(lst[i][i] for i in range(100))
#         diag2 = sum(lst[i][99-i] for i in range(100))
#         max_sum = max(max_sum, diag1, diag2)

#         print(f'#{tc} {max_sum}')
#     except (EOFError):
#         break

# import sys
# sys.stdin = open('input.txt')

# for _ in range(10):
#     tc = int(input())  # 케이스 번호
#     arr = [list(map(int, input().split())) for _ in range(100)]

#     max_sum = 0
#     diag1 = diag2 = 0

#     for i in range(100):
#         row_sum = col_sum = 0
#         for j in range(100):
#             row_sum += arr[i][j]
#             col_sum += arr[j][i]
#         max_sum = max(max_sum, row_sum, col_sum)
#         diag1 += arr[i][i]
#         diag2 += arr[i][99-i]

#     max_sum = max(max_sum, diag1, diag2)

#     print(f'#{tc} {max_sum}')
