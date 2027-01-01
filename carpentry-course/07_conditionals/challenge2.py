b = 100
a = 5

if a < b*0.1:
    print("a is less than 10% of b")


if abs(a - b) < abs(b):
    print("a is within 10 percent of b")

print("a is within 10 percent of b", abs(a - b) <= abs(b))

print()
print(abs(-12))