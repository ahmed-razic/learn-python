import numpy

numbers = [0,0,1,3,1,2,4,7,8,3,3,3,10,5,7,4,7,7,12]
names = ["Ahmed", "Ibrahim", "Merjema", "Amina"]
booleans = [True, False, False, True]
empty = []


print(numbers, names, booleans, empty)
print(type(names), type(booleans))

import array
reals = array.array('f', [1.1, 2.2, 3.3])
print(reals[0])

doubles = numpy.array([0,0,1,3,1,2,4,7,8,3,3,3,10,5,7,4,7,7,12], dtype = numpy.float64)
print(doubles[3])

int_num_1 = numpy.loadtxt(fname='data1.csv',delimiter=',')
int_num_2 = numpy.loadtxt(fname="../data/inflammation-01.csv", delimiter=",")
                         
print(int_num_1)
print("\n============================\n")
print(int_num_2)

print("\n============================\n\n")

num = numpy.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], dtype=numpy.float64)
print(num[2])
print(type(num))
print(num.size)
print(num.shape)

print("\n============================\n\n")

data1 = numpy.loadtxt(fname='data1.csv', delimiter=',')
data2 = numpy.loadtxt(fname='data2.csv', delimiter=',')
data3 = numpy.loadtxt(fname='data3.csv', delimiter=',')

print(data1)
print(data2)
print(data3)

print(numpy.shape(data1))
print(numpy.shape(data2))
print(numpy.shape(data3))

print(numpy.size(data1))
print(numpy.size(data2))
print(numpy.size(data3))

print("\n============================\n\n")
print(data3)
print()
print(data3[0,:])
print()
print(data3[2,:])
print()
print(data3[:, 4])
print("--------------------")
print(data3)
print(data3[:,7:9])

print("--------------------")
print(numpy.max(data3, axis=0))
print(numpy.max(data3, axis=1))

print(numpy.max(data3))