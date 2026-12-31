import glob
import numpy
import matplotlib.pyplot

#find paths to data files and sort the list alhpabetically
filenames = sorted(glob.glob('../data/inflammation*.csv'))

# #check if files are found and sorted
# for file in filenames:
#     print(file)

#take just first three files
filenames = filenames[0:3]

# #check again
# for file in filenames:
#     print(file)

#plot the data

for filename in filenames:
    print(filename)

    data = numpy.loadtxt(fname=filename, delimiter=',')
    fig = matplotlib.pyplot.figure(figsize=(10.0, 3.0))

    axes1 = fig.add_subplot(1, 3, 1)
    axes2 = fig.add_subplot(1, 3, 2)
    axes3 = fig.add_subplot(1, 3, 3)

    axes1.set_ylabel('average')
    axes1.set_xlabel('days')
    axes1.plot(numpy.mean(data, axis=0))
    
    axes2.set_ylabel('max')
    axes2.set_xlabel('days')
    axes2.plot(numpy.max(data, axis=0))

    axes3.set_ylabel('min')
    axes3.set_xlabel('days')
    axes3.plot(numpy.min(data, axis=0))

    fig.tight_layout()

    imagename = filename[8:23] + '.png'
    matplotlib.pyplot.savefig(imagename)

    matplotlib.pyplot.show()