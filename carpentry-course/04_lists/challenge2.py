primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

subset1 = primes[0:12:3]
print('subset1: ', subset1)

subset2 = primes[0:12:3]
print('subset2-drop2: ', subset2)

subset3 = primes[0:12:2]
print('subset3-drop1: ', subset3)

subset4 = primes[0:12:1]
print('subset4-drop0: ', subset4)

print(primes)

print('\n===========================\n')
beatles = 'jkhsd sdkj hff sfdk hsdf khsdfk sfsd'
every_other_char = beatles[::2]
print('every other: ', every_other_char)