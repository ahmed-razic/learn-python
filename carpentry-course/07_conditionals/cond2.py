import numpy
data = numpy.loadtxt(fname = '../data/inflammation-01.csv', delimiter = ',')

max_inflammation = numpy.max(data, axis=0)
min_inflammation = numpy.min(data, axis=0)

max_inflammation_0 = max_inflammation[0]
max_inflammation_20 = max_inflammation[20]

if max_inflammation_0 == 0 and max_inflammation_20 == 0:
    print("Suspiciosly looking maxima")

