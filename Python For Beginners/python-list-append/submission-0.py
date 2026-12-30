from typing import List # this is used to add type hints for List type

def append_to_list(my_list: List[int], elements: List[int]) -> List[int]:
    
    # my_list = []
    # for i in elements:
    #     print("checking ", i)
    #     new_list = my_list.append(elements)
    #     print("checking ", new_list)
    # return new_list

    list_one = my_list
    list_two = elements

    combination = list_one + list_two

    return combination


# do not modify below this line
print(append_to_list([1, 2, 3], [4, 5]))
print(append_to_list([], [1, 2, 3, 4]))
