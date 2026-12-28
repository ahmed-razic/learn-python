import numpy

A = numpy.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
print('A = ')
print(A)

B = numpy.hstack([A, A])
print('B = ')
print(B)

C = numpy.vstack([A, A])
print('C = ')
print(C)

D = numpy.hstack([C, C])
print('D = ')
print(D)

print(A)
E = numpy.vstack([A[:,0], A[:,2]])
print('E = ')
print(E)

F = numpy.hstack([A[:,:1], A[:,-1:]])
print('F = ')
print(F)

print()
print(A)

print()
print(A[:,:])
print(A[0,:])
print(A[:,0])
print(A[:,:1])
print(A[:,-1:])

print()
print(numpy.hstack([A[:,:1], A[:,-1:]]))
