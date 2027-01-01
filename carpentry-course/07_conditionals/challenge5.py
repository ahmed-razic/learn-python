text = 'This is a sentence with a few words in it and a lot of vowels.'

vowel_count = 0
for char in text:
    if char in 'aeiouAEIOU':
        vowel_count += 1
        print(char)

print(f'The number of vowels in the text is: {vowel_count}')
print('vowels number:', vowel_count)
print('vowels number:', str(vowel_count))
