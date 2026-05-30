n = int(input())


A = []
for _ in range(n):
    row = list(map(int, input().split()))
    A.append(row)


B = []
for _ in range(n):
    row = list(map(int, input().split()))
    B.append(row)


result = [[0 for _ in range(n)] for _ in range(n)]

for i in range(n):
    for j in range(n):
        for k in range(n):
            result[i][j] += A[i][k] * B[k][j]


for row in result:
    print(' '.join(map(str, row)))