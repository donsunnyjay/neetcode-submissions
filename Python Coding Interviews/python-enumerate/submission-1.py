from typing import List


def get_index_of_seven(nums: List[int]) -> int:

    for i, n in enumerate(nums):
        if n == 7:
           return i
    return -1


def get_dist_between_sevens(nums: List[int]) -> int:

    #declare first_index with a variable (not found yet)
    first_index = -1
    
    #Iterate through the nums list using the enumarate function which retrieves the index and the number from the list
    for i, n in enumerate(nums):

        #Check for the first occurrence of 7
        if n == 7:
            #check if the first_index is still -1 i.e nothing found yet
            if first_index == -1:
                #update it to the index of the first occurrence of 7
                first_index = i
            #else branch runs when the first_index value is no longer -1 and this is the second index so we should be good to find the distance
            else:
                return i - first_index
            


# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
