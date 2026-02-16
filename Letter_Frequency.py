def letter_frequency(ciphertext):
    letters = "ETAOINSHRDLCUMWFGYPBVKJXQZ" # letters in order of frequency of appearance in English

    frequencies = {chr(i): 0 for i in range(65, 91)} # dictionary of each letter and count of how many times it appears in the ciphertext (starts at 0)
    
    # get frequency of each letter in ciphertext
    for char in ciphertext:
        frequencies[char] += 1

    # sort by frequency
    ciphertext_frequencies = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)

    # convert to plaintext
    plaintext = ''

    # for each character in the ciphertext, match the frequency of the letter to the english letter of the same order of frequency
    for char in ciphertext:
        for i in range(len(ciphertext_frequencies)):
            if char == ciphertext_frequencies[i][0]:
                plaintext += letters[i]

    return(plaintext)

ciphertext = 'UZQSOVUOHXMOPVGPOZPEVSGZWSZOPFPESXUDBMETSXAIZVUEPHZHMDZSHZOWSFPAPPDTSVPQUZWYMXUZUHSXEPYEPOPDZSZUFPOMBZWPFUPZHMDJUDTMOHMQ'

print(letter_frequency(ciphertext.upper()))

