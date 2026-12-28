import numpy
data = numpy.loadtxt(fname='../data/inflammation-01.csv', delimiter=',')
patient3_week1 = data[2, :7]

print(patient3_week1)

print()
diff_1 = numpy.diff(patient3_week1)
print(diff_1)

diff_all = numpy.diff(data, axis=1)
print(diff_all)
print(diff_all.shape)
max_diff_signed = numpy.max(diff_all, axis=1)
print(max_diff_signed)
print(max_diff_signed.shape)

print()
max_diff_abs = numpy.max(numpy.absolute((diff_all)), axis=1)
print(max_diff_abs)