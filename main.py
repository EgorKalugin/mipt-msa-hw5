import requests
from collections import Counter


def get_text(url):
    response = requests.get(url)
    return response.text


def count_all_word_frequencies(text, words_to_count):
    word_counts = Counter(text.split())
    return {word: word_counts.get(word, 0) for word in words_to_count}


def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    words_to_count = set()
    with open(words_file, 'r') as file:
        for line in file:
            word = line.strip()
            if word:
                words_to_count.add(word)

    text = get_text(url)
    frequencies = count_all_word_frequencies(text, words_to_count)

    print(frequencies)


if __name__ == "__main__":
    main()
