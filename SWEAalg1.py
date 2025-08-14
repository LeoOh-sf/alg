# def main():
#     diff_total = 0
#     n = int(input())
#     nums = map(int, input().split()) 
#     a = [255 - i for i in range(n)]
#     neighbors = [a[i] for i in (n-2, n-1, n+1, n+2) if 0 <= i < n]

#     if a[nums] > max(neighbors):
#         diff = a[nums] - max(neighbors)
#         diff += diff_total

#     return diff_total

# main()


# T = int(input())

# for tc in(1, T+1):
#     N = int(input())
#     Li = list(map(int, input().split()))
#     result = max(Li)-min(Li)
#     print(f'{tc} {result}')

# T = int(input())

# for tc in(1, T+1):
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(1, T+1)]
    
#     dat = [0] * 10000001

#     for i in range(H):
#         for j in range(W):
#             number = table[i][j]
#             dat[number] += 1

#     print(f'#{tc} {dat.index(max(dat))}')

# T = int(input())

# for tc in range(1, T+1):
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(H)]
    
#     dat = [0] * 10000001
#     max_count = 0
#     max_index = None

#     for i in range(H):
#         for j in range(W):
#             number = table[i][j]
#             dat[number] += 1

#             if max_count < dat[number]:
#                 max_count = dat[number]
#                 max_index = number

# print(f'#{tc} {max_index}')

# T = int(input())

# for tc in range():
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(H)]

#     apt_pop = [0] * 1000001
#     bl_pop = [0] * 1000001

#     for i in range(H):
#         for j in range(W):
#             number = table[i][j]
#             apt_pop[number] += 1

#     BH, BW = map(int, input().split())
#     table_bl = [list(map(int, input().split())) for _ in range(H)]
#     for bi in range(BH):
#         for bj in range (BW):
#             number1 = table[bi][bj]
#             bl_pop += 1

# print(f'{tc} {bl_pop} {apt_pop}')


# T = int(input())
# for tc in range(1, T+1):
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(H)]

#     BH, BW = map(int, input().split())
#     table_bl = [list(map(int, input().split())) for _ in range(BH)]

#     black_set = set()
#     for bi in range(BH):
#         for bj in range(BW):
#             black_set.add(table_bl[bi][bj])

#     black_count = 0
#     total = 0
#     for i in range(H):
#         for j in range(W):
#             total += 1
#             if table[i][j] in black_set:
#                 black_count += 1

#     normal_count = total - black_count
#     print(f"#{tc} {black_count} {normal_count}")

# T = int(input())

# for tc in range(1, T+1):
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(H)]
    
#     dat = [0] * 10000001
#     max_count = 0
#     max_index = None

#     for i in range(H):
#         for j in range(W):
#             number = table[i][j]
#             dat[number] += 1

#             if max_count < dat[number]:
#                 max_count = dat[number]
#                 max_index = number

# print(f'#{tc} {max_index}')

# T = int(input())

# for tc in range(1, T + 1):
#     H, W = map(int, input().split())
#     table = [list(map(int, input().split())) for _ in range(H)]

#     dat = [0] * 10000001

#     max_count = 0
#     max_index = 0

#     for i in range(H):
#         for j in range(W):
#             number = table[i][j]
#             dat[number] += 1

#             if max_count < dat[number]:
#                 max_count = dat[number]

#     for i in range(10000001):
#         if dat[i] == max_count:
#             max_index = i
#             break

#     print(f'#{tc} {max_index}')

# tc = 1
# while True:
#     try:
#         line = input().strip()
#     except EOFError:
#         break
#     if not line:
#         continue  


#     try:
#         N = int(line)
#     except ValueError:
#         break  

#     heights_line = input().strip()
#     if not heights_line:
#         break
#     heights = list(map(int, heights_line.split()))
#     if len(heights) < N:

#         break

#     total_view = 0
#     for i in range(2, N - 2):

#         neighbor_max = heights[i - 2]
#         if heights[i - 1] > neighbor_max:
#             neighbor_max = heights[i - 1]
#         if heights[i + 1] > neighbor_max:
#             neighbor_max = heights[i + 1]
#         if heights[i + 2] > neighbor_max:
#             neighbor_max = heights[i + 2]

#         if heights[i] > neighbor_max:
#             total_view += heights[i] - neighbor_max

#     print(f"#{tc} {total_view}")
#     tc += 1

# T = int(input())

# total_b_of_min = 10
# total_b_of_max = 0

# for tc in range(1, T - 1):
#     a, b = map(int, input().split())
#     for i in range(a):
#         numbers = map(int, input().split())
#         tot_of_b = numbers[i] + numbers[i-1] + numbers [i+1] 
#         if tot_of_b < total_b_of_min:
#             total_b_of_min = tot_of_b 
#         if tot_of_b > total_b_of_max:
#             total_b_of_max = tot_of_b 
#         d = total_b_of_max - total_b_of_min

# print(f'#{tc} {d}')

# 3
# 10 3
# 1 2 3 4 5 6 7 8 9 10
# 10 5
# 6262 6004 1801 7660 7919 1280 525 9798 5134 1821
# 20 19
# 3266 9419 3087 9001 9321 1341 7379 6236 5795 8910 2990 2152 2249 4059 1394 6871 4911 3648 1969 2176

# T = int(input())
# for tc in range(1, T+1):
#     a, b = map(int, input().split())
#     arr = list(map(int, input().split()))

#     if b > a:
#         sum_of_ab = sum(arr)
#         min_s = max_s = sum_of_ab
#     else:     
#         sum_of_ab = sum(arr[:b])
#         min_s = max_s = sum_of_ab
#         for i in range(b, a):
#             sum_of_ab += arr[i] - arr[i - b]
#             if sum_of_ab < min_s:
#                 min_s = sum_of_ab
#             if sum_of_ab > max_s:
#                 max_s = sum_of_ab

#     diff = max_s - min_s
#     print(f"#{tc} {diff}")

# T = int(input())

# for _ in range (T):
#     line = input().strip()
#     cumul = 0
#     total = 0
#     for ch in line:
#         if ch == 'O':
#             cumul += 1
#             total += cumul
#         else:
#             cumul = 0

#     print(total)

