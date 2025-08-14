n = int(input())
memo = {}

def fibonacci(n):
    if n <= 1:
        return n
    if memo.get(n):
        return memo[n]

    memo[n] = fibonacci(n-1) + fibonacci(n-2)
    return memo[n]

print(fibonacci(n))

def fibonacci(n):
    if n <= 1:
        return n
    
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))

