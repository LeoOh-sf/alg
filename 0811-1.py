import sys
sys.stdin = open("input.txt")

T = int(input())

for tc in range (1, T+1):
    word = list(input().strip())
    arr = [0] * 26  
    for ch in word:
        arr[ord(ch) - 97] += 1
    
    print(f"#{tc}", *arr)