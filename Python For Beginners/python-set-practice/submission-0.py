from typing import List

def contains_duplicate(words: List[str]) -> bool:
    duplicate = set()

    for i in words:
        if i in duplicate:
            return True
        else:
            duplicate.add(i)
    return False

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
