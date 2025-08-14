import sys
sys.stdin =open('input.txt')

def find_max_pal_len(grid):
    N = len(grid)

    for L in range(N, 0, -1):

        for r in range(N):
            row = grid[r]
            for c in range(N - L + 1):
                s = row[c:c+L]
                if s == s[::-1]:
                    return L  

        for c in range(N):
            for r in range(N - L + 1):
                ok = True
                for k in range(L // 2):
                    if grid[r + k][c] != grid[r + L - 1 - k][c]:
                        ok = False
                        break
                if ok:
                    return L

    return 1  

for tc in range(1, 11):
    n = input().strip()  
    board = [input().strip() for _ in range(100)]
    ans = find_max_pal_len(board)
    print(f'#{tc} {ans}')