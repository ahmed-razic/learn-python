names = ['ahmed', 'amina', 'ibrahim', 'merjema']
print(names)

mild_salsa = ['peppers', 'onions', 'cilantro', 'tomatoes']
hot_salsa = mild_salsa
print('mild salsa', mild_salsa)
print('hot salsa', hot_salsa)

#changed first element in hot_salsa 
hot_salsa[0] = 'hot peppers'
#because hot_salsa points to the same list data in the memory
#this will change first element in mild_salsa as well.

print('mild salsa', mild_salsa)
print('hot salsa', hot_salsa)

#in order to be independent:
print('\n==========================')
mild_salsa_2 = ['peppers', 'onions', 'cilantro', 'tomatoes']
hot_salsa_2 = list(mild_salsa_2)

print('mild salsa 2', mild_salsa_2)
print('hot salsa 2', hot_salsa_2)

hot_salsa_2[0] = 'hot peppers'

print('mild salsa 2', mild_salsa_2)
print('hot salsa 2', hot_salsa_2)