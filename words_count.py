import sys

words_count_dict = {}


with open('random_text.txt', 'r') as file:
    content = file.read()
    #print(type(content))

N = len(sys.argv)
#print(f"Number of command-line arguments: {N}")

listed_content = content.split()

for word in listed_content:
    for i in listed_content:
        if word == i:
            if word in words_count_dict:
                words_count_dict[word] += 1
            else:
                words_count_dict[word] = 1

sorted_words = dict(sorted(words_count_dict.items(), key=lambda item: item[1], reverse=True))


for i in range(N):
    word, count = list(sorted_words.items())[i]
    print(f"{i + 1} - word \"{word}\" appears {count} times")
