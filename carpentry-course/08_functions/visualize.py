import numpy as np
import matplotlib.pyplot
import glob

def visualize(filename):
    data = np.loadtxt(fname=filename, delimiter=',')
    fig = matplotlib.pyplot.figure(figsize=(10.0, 3.0))

    axes1 = fig.add_subplot(1, 3, 1)
    axes2 = fig.add_subplot(1, 3, 2)
    axes3 = fig.add_subplot(1, 3, 3)

    axes1.set_ylabel('Average')
    axes1.plot(np.mean(data, axis=0))

    axes2.set_ylabel('Max')
    axes2.plot(np.max(data, axis=0))

    axes3.set_ylabel('Min')
    axes3.plot(np.min(data, axis=0))

    fig.tight_layout()
    matplotlib.pyplot.savefig('visualization.png')
    matplotlib.pyplot.show()


def detect_problems(filename):
    data = np.loadtxt(fname=filename, delimiter=',')

    max_values = np.max(data, axis=0)
    sum = np.sum(np.min(data, axis=0))

    if max_values[0] == 0 and max_values[20] == 20:
        print('Suspicious data detected.')
    elif sum == 0:
        print('Minima add up to zero. Healthy patient detected.')
    else:
        print('Data looks OK.')

filenames = sorted(glob.glob('../data/inflammation*.csv'))

for filename in filenames:
    print(f'Processing {filename}')
    visualize(filename)
    detect_problems(filename)


