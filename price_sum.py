import csv

adult_sum = 0.0
pensioner_sum = 0.0
child_sum = 0.0

with open('products.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)
    
    for row in reader:
        if len(row) >= 2:
            category = row[0].strip()
            try:
                spent = float(row[1])
                
                if category == 'взрослый':
                    adult_sum += spent
                elif category == 'пенсионер':
                    pensioner_sum += spent
                elif category == 'ребёнок':
                    child_sum += spent
            except ValueError:
                continue

print(f"{adult_sum:.2f} {pensioner_sum:.2f} {child_sum:.2f}")