from typing import List # this is used to add type hints for List type

def get_sum(nums: List[int]) -> int:
    # sum_list = sum(nums)
    # return sum_list

    manual_sum = 0
    for number in nums:
        manual_sum += number
    return manual_sum

def get_min(nums: List[int]) -> int:

    # min_list = min(nums)
    # return min_list

    min = nums[0]

    for number in nums:
        if number < min:
            min = number
    return min

    

def get_max(nums: List[int]) -> int:
    # max_list = max(nums)
    # return max_list

    max = nums[0]

    for number in nums:
        if number > max:
            max = number

    return max

# do not modify below this line
print(get_sum([1, 2, 3, 4, 5]))
print(get_sum([5, 4, 5, 6]))

print(get_min([7, 3, 4, 5]))
print(get_min([5, 4, 5, 6]))

print(get_max([7, 3, 4, 5]))
print(get_max([5, 4, 5, 6]))
