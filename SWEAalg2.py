for tc in range(1, 11):
    Dump = int(input())
    height = list(map(int, input().split()))
    for _ in range(Dump):
        max_num = height.index(max(height))
        min_num = height.index(min(height))
        
        height[max_num] -= 1
        height[min_num] += 1

    result = max(height) - min(height)
    print(f'#{tc} {result}')
