filenames = [
    'inflammation-01.csv',
    'myscript.py',
    'inflammation-02.csv',
    'small-01.csv',
    'small-02.csv'
    ]

large_files = []
small_files = []
other_files = []

for filename in filenames:
    if filename.startswith('inf'):
        large_files.append(filename)

    elif filename.startswith('sma'):
        small_files.append(filename)

    else:
        other_files.append(filename)

print(f'large_files: {large_files}')
print(f'small_files: {small_files}')
print(f'other_files: {other_files}')

print('\n====================================\n')
print('large files:', large_files)
print('small files:', small_files)
print('other files:', other_files)