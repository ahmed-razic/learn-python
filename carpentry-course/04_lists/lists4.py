binomial_name = 'Drosophila melanogaster'

group = binomial_name[0:10]
print('group: ', group)

species = binomial_name[11:]
print('species: ', species)

chromosomes = ['X', 'Y', '2', '3', '4']
autosomes = chromosomes[2:5]
print('autosomes: ', autosomes)

last = chromosomes[-1]
print('last: ', chromosomes[-1])

print('\n==========================\n')

months = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
print(len(months))

sond = months[8:12]
print('sond:', sond)

sond = months[8:]
print('sond:', sond)

sond = months[8:len(months)]
print('sond:', sond)






