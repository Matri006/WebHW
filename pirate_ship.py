n, m = map(int, input().split())
items = []

for _ in range(m):
    name, weight, value = input().split()
    weight = int(weight)
    value = int(value)
    items.append((name, weight, value, value / weight))

items.sort(key=lambda x: x[3], reverse=True)

total_weight = 0
result = []

for name, weight, value, _ in items:
    if total_weight >= n:
        break
    
    remaining = n - total_weight
    
    if weight <= remaining:

        result.append((name, weight, value))
        total_weight += weight
    else:

        fraction = remaining / weight
        part_value = value * fraction
        result.append((name, round(remaining, 2), round(part_value, 2)))
        total_weight = n
        break

for name, weight, value in result:
    print(f"{name} {weight} {value}")