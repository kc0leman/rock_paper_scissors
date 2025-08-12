import string
import nltk
from nltk.corpus import stopwords
# from collections import Counter # Can be used and then instead of for loop you can use word_freq = Counter(words) in this instance

def count_words_in_file():
    with open("level_up_practice.txt", "r") as file:
        text = file.read()



    text = text.lower()
    text = text.translate(str.maketrans("","",string.punctuation))

    words = text.split()

    stop_words = set(stopwords.words('english'))
    
    word_freq = {}
    # word_freq[word] = word_freq.get(word, 0) + 1    # This is a shorter method
    for word in words:
        if word not in stop_words:      # this is the stopwords command line; make sure indentions stay consistent and indent next line if this line is used
               word_freq[word] = word_freq.get(word, 0) + 1
        #     if word in word_freq:
        #         word_freq[word] += 1
        # else:
        #     word_freq[word] = 1

    return word_freq

result = count_words_in_file()
print(result)

def sort_by_frequency(item):
    return item[1]
sorted_words = sorted(result.items(), key=sort_by_frequency, reverse=True)
for word, freq in sorted_words:
    print(word, freq)

output_filename = 'results.txt'
with open(output_filename, "w") as out_file:
        for word, freq in sorted_words:
            out_file.write(f"{word}: {freq}\n")