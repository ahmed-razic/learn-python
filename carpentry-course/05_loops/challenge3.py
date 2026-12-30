list1 = [10, 20, 30, 40, 50]

result = enumerate(list1)

for i, v in result:
    print(i, v)

print('\n====xpolynomial=====\n')

x = 5
coefs = [2, 4, 3]

y = coefs[0]*x**0 + coefs[1]*x**1 + coefs[2]*x**2
print('y at x = 5 is:', y)

y = 0
print('\n====xpolynomial with enumerate=====\n')
for exp, coef in enumerate(coefs):
    y += coef*x**exp

print('y at x = 5 is:', y)

