import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(fname='../data/inflammation-01.csv', delimiter=',')
print(data)
print()

st_deviation = np.std(data, axis=0)

fig = plt.figure(figsize=(5.0, 10.0))

figure1 = fig.add_subplot(3, 1, 1)
figure2 = fig.add_subplot(3, 1, 2)
figure3 = fig.add_subplot(3, 1, 3)

figure1.set_xlabel('Days')
figure1.set_ylabel('Standard deviation')
figure1.set_title('Figure 1')
figure1.plot(st_deviation)

figure2.set_xlabel('Days')
figure2.set_ylabel('Standard deviation')
figure2.set_title('Figure 2')
figure2.plot(st_deviation)

figure3.set_xlabel('Days')
figure3.set_ylabel('Standard deviation')
figure3.set_title('Figure 3')
figure3.plot(st_deviation)

fig.tight_layout()

plt.savefig('standard_deviation.png')
plt.show()