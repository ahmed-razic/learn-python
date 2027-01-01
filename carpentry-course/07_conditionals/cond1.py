num = 33
if num > 33:
    print('greater')
elif num < 33:
    print ('smaller')
else:
    print('equal')

vowels = ['a', 'e', 'i', 'o', 'u']



# Use == and != to compare values (such as numbers, strings, and lists), 
# and reserve is and is not for checking object identity—most commonly 
# against None (for example, if value is None)

# Membership operators (in, not in) 
print('a in vowels:', 'a' in vowels)
print('b not in vowels:', 'b' not in vowels)

nums = [1, 2, 3, 4, 5]
if 3 in nums:
    print('3 is in nums')

if 6 not in nums:
    print('6 is not in nums')

# Identity operators (is, is not) 
x = [10, 12.5, 'hello']
y = [10, 12.5, 'hello']
z = x

print('x == y:', x == y)  # True, because the contents are the same
print('x is y:', x is y)  # False, because they are different objects

print('x == z:', x == z)  # True, because the contents are the same
print('x is z:', x is z)  # True, because z references the same object as x

print('x is not y:', x is not y)  # True, because they are different objects


