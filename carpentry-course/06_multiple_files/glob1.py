import glob

all_files = glob.glob('../data/inflammation*.csv')
sorted_files = sorted(all_files)

for file in sorted_files:
    print(file)