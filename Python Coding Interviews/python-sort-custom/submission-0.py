from typing import List


def sort_words(words: List[str]) -> List[str]:
    words.sort(key=get_word_length, reverse=True)
    return words

def get_word_length(word: str) -> int:
    word_length = len(word)
    return word_length

def sort_numbers(numbers: List[int]) -> List[int]:
    numbers.sort(key=get_abs_number)
    return numbers

def get_abs_number(number: int) -> int:
    abs_number = abs(number)
    return abs_number

# do not modify below this line
print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))
