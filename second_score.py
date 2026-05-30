n = int(input())
arr = list(map(int, input().split()))

max_score = max(arr)
second_max = max([x for x in arr if x != max_score])
print(second_max)