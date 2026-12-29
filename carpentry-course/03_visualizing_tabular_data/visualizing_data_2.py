import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(fname='../data/inflammation-01.csv', delimiter=',')
print(data)
print()

print(np.min(data, axis=0))
print(np.min(np.min(data, axis=0)))

print(np.max(data, axis=0))
print(np.max(np.max(data, axis=0)) *1.1)

fig = plt.figure(figsize=(10.0, 7.0))

plot1 = fig.add_subplot(2, 3, 1)
plot2 = fig.add_subplot(2, 3, 2)
plot3 = fig.add_subplot(2, 3, 3)
plot4 = fig.add_subplot(2, 3, 4)
plot5 = fig.add_subplot(2, 3, 5)
plot6 = fig.add_subplot(2, 3, 6)

plot1.set_xlabel('days')
plot1.set_ylabel('average')
plot1.set_title('Average values per days')
plot1.set_ylim(np.min(np.min(data, axis=0)), np.max(np.mean(data, axis=0)) * 1.1)
plot1.plot(np.mean(data, axis=0), drawstyle='steps-mid')

plot2.set_xlabel('days')
plot2.set_ylabel('max')
plot2.set_title('Maximum values per days')
plot2.plot(np.max(data, axis=0), drawstyle='steps-mid')

plot3.set_xlabel('days')
plot3.set_ylabel('min')
plot3.set_title('Minimum values per days')
plot3.plot(np.min(data, axis=0), drawstyle='steps-mid')

plot4.set_xlabel('days')
plot4.set_ylabel('average 2')
plot4.set_title('Average values per days 2')
plot4.plot(np.mean(data, axis=0), drawstyle='steps-mid')

plot5.set_xlabel('days')
plot5.set_ylabel('max 2')
plot5.set_title('Maximum values per days 2')
plot5.plot(np.max(data, axis=0), drawstyle='steps-mid')

plot6.set_xlabel('days')
plot6.set_ylabel('min 2')
plot6.set_title('Minimum values per days 2')
plot6.plot(np.min(data, axis=0), drawstyle='steps-mid')

fig.tight_layout()

plt.savefig('inflammation.png')
plt.show()

