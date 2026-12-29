import numpy as np
import matplotlib.pyplot as mp

data = np.loadtxt(fname='../data/inflammation-01.csv', delimiter=',')
print(data)
print()

image = mp.imshow(data)

print(data[:,0:1])
# av_plot = mp.plot(np.mean(data, axis=0))
# mp.show()

# max_plot = mp.plot(np.max(data, axis=0))
# mp.show()

# min_plot = mp.plot(np.min(data, axis=0))
# mp.show()

