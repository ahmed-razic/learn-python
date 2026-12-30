numbers = range(1,4)
for num in numbers:
    print(num)

print()

for numbers in range(1,12,2):
    print(numbers)

word = 'oxygen'
i = 0
for letter in word:
    i += 1
    print(letter)

print(i)

power = 5 ** 3
print(power)

result = 1
fives = [5, 5, 5]
for five in fives:
    result *= five

print(result)

print('\n====================\n')
result = 1
for number in range(5,8):
    result = result * 5
    print(result)

print(result)