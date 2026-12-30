odds = [1, 3, 5, 7, 9]
print('odds are: ', odds)

print('first element: ', odds[0])
print('last element: ', odds[4])
print('-1 element: ', odds[-1])
print('-2 element: ', odds[-2])
#print('-10 element: ', odds[-10])
odds[4] = 11
print('changed last element', odds[-1])
print(odds)
print()

names = ['ahmed', 'amina', 'ibrahim', 'merjema']
print(names)
names[0] = 'ddd'
print(names)

name = 'Mujo'
print(name[0])
print(name[1])
print(name[2])
print(name[3])

#name[0]='S'    TypeError: 'str' object does not support item assignment
