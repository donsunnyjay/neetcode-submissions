from typing import List

def read_integers() -> List[int]:
    
    user_input  = input().split(",")
    new_list = []

    for item in user_input:
        new_list.append(int(item))
    return new_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
