element = 'oxygen'
element2 = 'carpenter'
element3 = 'hi'

array1 =[
    [0, 1, 2, 3, 4, 5],
    [10, 11, 12, 13, 14, 15],
    [20, 21, 22, 23, 24, 25]
]

print('first three characters: ',element[:3])
print('last three characters: ',element[3:])
print('last three characters: ',element[3:6])
print(len(element))
print(element[:4])
print(element[4:])
print(element[:])

print()
print('element [-1]:', element[-1])
print('element [-2]:', element[-2])
print('element [1:-1]', element[1:-1])

print()
print('last three elements:', element[-3:])
print('last three elements:', element2[-3:])
print('last three elements:', element3[-3:])

print('\nThin slices')
print(element[3:3])
print(array1[1:1][0:2])

