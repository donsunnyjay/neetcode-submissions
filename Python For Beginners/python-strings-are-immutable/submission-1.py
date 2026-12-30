def remove_fourth_character(word: str) -> str:
    first_chars = word[:3]
    last_chars = word[4:]
    if len(word) >= 4:
        new_word = first_chars + last_chars
        return new_word
    return word

# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
