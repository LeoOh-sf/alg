lst = [list(input().strip()) for _ in range(5)]
length = max(len(J) for J in lst)
out = []

for i in range(length):
    for j in range (len(lst)):
        if i < len(lst[j]):
            out.append(lst[j][i])

final_out = ''.join(out)

print(final_out)


