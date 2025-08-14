import sys
sys.stdin = open("input.txt")

priority = {'(': 0, '+': 1, '*': 2}

def infix_to_postfix (tokens):
    stack =[]
    oper_stack = []

    for token in tokens:
        if token.isdigit():
            stack.append(token)
        elif token == '(':
            oper_stack.append(token)
        elif token == ')':
            top_oper = oper_stack.pop()
            while top_oper != '(':
                stack.append(top_oper)
                top_oper = oper_stack.pop()

        else:
            while oper_stack and priority[oper_stack[-1]] >= priority[token]:
                stack.append(oper_stack.pop())

            oper_stack.append(token)

    while oper_stack:
        stack.append(oper_stack.pop())
    return stack

def cal (tokens):
    stack = []
    for token in tokens:
        if token.isdigit():
            stack.append(int(token))
        else:
            num1 = stack.pop()
            num2 = stack.pop()
            if token == '+':
                stack.append(num1 + num2)
            else:
                stack.append(num1 * num2)

    return stack[0]

for tc in range (1, 11):
    N = int(input())
    row = input()
    postfix = infix_to_postfix(row)
    result = cal(postfix)
    print(f'#{tc} {result}')