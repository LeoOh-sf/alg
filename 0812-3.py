import sys
sys.stdin = open("input.txt")

for tc in range (1, 11):
    N, pswd = input().split()
    lst_pswd = list(pswd)
    stack = []

    for num in lst_pswd:
        if stack and stack[-1] == num:
            stack.pop()
        else:
            stack.append(num)

    print(f'#{tc} {"".join(map(str, stack))}')