class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        #declare counter variable to track max streak of consective 1s
        max_streak_count = 0

        #declare second counter variable to track the current streak of consecutive 1s
        current_streak = 0

        #iterate through each number in the nums list 
        for num in nums:
            #if the number is one
            if num == 1:
                #increment the current streak count by 1
                current_streak +=1

                #compare the max_streak_count and the current_streak to identify the maximum value
                max_streak_count = max(current_streak, max_streak_count)
            else:
                #else set the current streak to 0
                current_streak = 0
        #return the max streak count value
        return max_streak_count