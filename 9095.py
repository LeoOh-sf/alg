T = int(input())
a = (1, 2, 3)

for _ in range (T):
    target = int(input())
    result = 0
    def recur(total):
        global result
        if total == target:
            result += 1
            return
        if total > target:
            return
        recur (total + 1)
        recur (total + 2)
        recur (total + 3)

    recur(0)
    print(result)