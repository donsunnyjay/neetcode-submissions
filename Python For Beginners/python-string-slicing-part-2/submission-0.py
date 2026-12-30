def first_n_characters(s: str, n: int) -> str:
    first_n_characters = s[:n]
    return first_n_characters

def last_n_characters(s: str, n: int) -> str:
    last_n_characters = s[-n:]
    return last_n_characters
   

# do not modify below this line
print(first_n_characters("NeetCode", 3))
print(first_n_characters("NeetCode", 4))
print(first_n_characters("NeetCode", 8))

print(last_n_characters("NeetCode", 3))
print(last_n_characters("NeetCode", 4))
print(last_n_characters("NeetCode", 8))
