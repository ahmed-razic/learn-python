sample_ages = [10, 12.5, 'unknown', True]
print(sample_ages)
if(sample_ages[-1]):
    print(True)

odds = [1, 3, 7, 9]
odds.append(11)
print(odds)
num = odds.pop(2)
print(num)
print(odds)
num2 = odds.pop()
print(odds)
print(num2)
odds.append(13)
print(odds)
odds.insert(2, 5)
print(odds)
odds.insert(3, 7)
odds.insert(4, 11)
print(odds)
odds[4] = odds[5]
print(odds)
odds[5] = 11
print(odds)

odds.reverse()
print(odds)