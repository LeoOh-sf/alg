import sys
sys.stdin = open("input.txt")

for tc in range (1, 11):
    N = int(input())
    arr = list(input())
    stack = []
    valid = True

    if N % 2 == 1:
        print(f'#{tc} 0')
        continue    

    for w in arr:
        if w == ')':
            if len(stack) > 0 and stack[-1] == '(':
                stack.pop()
            else:
                valid = False
                break
        elif w == ']':
            if len(stack) > 0 and stack[-1] == '[':
                stack.pop()
            else:
                valid = False
                break
        elif w == '}':
            if len(stack) > 0 and stack[-1] == '{':
                stack.pop()
            else:
                valid = False
                break
        elif w == '>':
            if len(stack) > 0 and stack[-1] == '<':
                stack.pop()
            else:
                valid = False
                break
        else:
            stack.append(w)

    print(f'#{tc} 1' if valid else f'#{tc} 0')