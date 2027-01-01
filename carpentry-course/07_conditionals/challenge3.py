nuumbers = [-3, -2, 10, 13, 0, -7, 9, 1, -3, 0, 0, -2, 10, 13, -7, 9, 0, 1]

sum_negatives = 0
sum_positives = 0

for num in nuumbers:
    if num < 0:
        sum_negatives += num
    elif num == 0:
        print("Zero found, skipping...")
        continue
    else:
        sum_positives += num

print("Sum of negative numbers:", sum_negatives)
print("Sum of positive numbers:", sum_positives)