import sys
sys.stdin = open('input.txt')

def infix_to_postfix (token):
    stack = []
    oper_stack = []
    for i in token:
        if i.isdigit():
            stack.append(i)
        else: 
            if oper_stack:
                stack.append(oper_stack.pop())
                oper_stack.append(token)
            else:
                oper_stack.append(token)

        # 숫자는 stack에 바로 쌓아 줌
        # 연산자는 oper_stack에 쌓아 봄
            # 연산자는 oper_stack에 연산자가 있는지를 먼저 확인
            # 연산자가 기존에 존재하면 => 기존 연산자를 꺼내서 stack으로 이동/ 현재 연산자를 집어넣음
            # 연산자가 기존에 없다면 => 그대로 연산자 스택에 넣어줌
    stack.append(oper_stack.pop())
    return stack

def cal(token):
    stack = []
    for i in token:
        if i.isdigit():
            stack.append(int(i))
        else:
            num1 = stack.pop()
            num2 = stack.pop()
            stack.append(num1 + num2)
    return stack[0]

for tc in range (1, 11):
    N = int(input())
    row = input().strip()
    postfix = infix_to_postfix(row)
    result = cal(postfix)

    print(f'#{tc} {result}')