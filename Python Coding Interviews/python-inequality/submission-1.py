from typing import List


def is_arr_valid(names: List[str], max_length: int) -> bool:

    #Assign the length variable the length of the names list
    length = len(names)
    
    #Check if the length of the list is less than 0 and greater than or equal to the max_length parameter
    if 0 < length <= max_length:
        #return True or false
        return True
    return False



# do not modify below this line
print(is_arr_valid(["Alice", "Bob", "Charlie"], 3))
print(is_arr_valid(["Alice", "Bob", "Charlie"], 2))
print(is_arr_valid(["Alice", "Bob", "Charlie"], 0))
print(is_arr_valid(["Alice", "Bob", "Charlie"], 1))
print(is_arr_valid(["Alice", "Bob", "Charlie"], 4))
