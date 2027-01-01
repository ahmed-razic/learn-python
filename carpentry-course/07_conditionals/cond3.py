import numpy
data1 = numpy.loadtxt(fname = '../data/inflammation-01.csv', delimiter = ',')
data3 = numpy.loadtxt(fname = '../data/inflammation-03.csv', delimiter = ',')

#check minima at dataset data1
max_inflammation_0_1 = numpy.max(data1, axis=0)[0]
max_inflammation_20_1 = numpy.max(data1, axis=0)[20]

if max_inflammation_0_1 == 0 and max_inflammation_20_1 == 20:
    print("The maximum inflammation on day 0 is 0 and on day 20 is 20.\nLooks suspicious.")
elif numpy.sum(numpy.min(data1, axis=0)) == 0:
    print("There is at least one patient with no inflammation.\nLooks suspicious.")
else:
    print("The data looks ok.")


#check minima at dataset data3
max_inflammation_0_3 = numpy.max(data3, axis=0)[0]
max_inflammation_20_3 = numpy.max(data3, axis=0)[20]
if max_inflammation_0_3 == 0 and max_inflammation_20_3 == 20:
    print("The maximum inflammation on day 0 is 0 and on day 20 is 20.\nLooks suspicious.")
elif numpy.sum(numpy.min(data3, axis=0)) == 0:
    print("There is at least one patient with no inflammation.\nLooks suspicious.")
else:
    print("The data looks ok.")


