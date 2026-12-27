print('Selamun alejkum')
import numpy

data = numpy.loadtxt(fname='../data/inflammation-01.csv', delimiter=',')
print(data)
print(type(data))
print(data.dtype)
print(data.shape)
print(data.size)

print('\nValues in data')
print(data[0,0])
print(data[29,18])
print(data[29,19])
print(data[29,20])

print('\nSelect parts of lines')
print(data[0:4, 0:10])
print()
print(data[5:10, 0:10])
print()
small = data[:3, 36:]
print(small)

print(numpy.mean(data, axis=0).size)
print(numpy.mean(data, axis=0).shape)
print()

minval, maxval, stdval = numpy.min(data), numpy.max(data), numpy.std(data)

print('Min value:', minval)
print('Max value:', maxval)
print('Std deviation:', stdval)

print()
patient_0_max_infl = numpy.max(data[0,:])
print('Patient 0 max inflammation: ', patient_0_max_infl)

print()
max_infl_for_each_patient = numpy.max(data, axis=1)
print(max_infl_for_each_patient)
print(max_infl_for_each_patient.size)

print()
avr_per_day = numpy.mean(data, axis=0)
print(avr_per_day)
print(avr_per_day.shape)
print(avr_per_day.size)

print()
print(numpy.mean(data, axis=1))