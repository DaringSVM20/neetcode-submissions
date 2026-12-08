class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
# So what we want is to take index i=0, find other index j so num[0] + num[j] = target, keep iterating i till we find the i,j pair.
# Okay so we shall use a dictionary apparently but we store the index so we update the value each time rather than adding or subtracting to or from it.
# Apparently I have to use 'enumerate' which takes in/ gives out index, value somehow, syntax: for i, num in enumerate(nums):
        seen = dict()
        for i, num in enumerate(nums):
            remaining = target - num
            if remaining in seen: # Condition to check if we have already seen the 'remaining' num's index.
                return [seen[remaining], i] # Return indices (since that's what the question wants from us) of the 'remaining' variable and the current iteration since they both add up to target.
            seen[num] = i # Oh so what this sentence here does is that - if the 'if' condition doesn't return the answer means we have more searching to do in which case to add the current i-th iteration key-index pair in the dict before moving onto the next iteration of the for loop.

# OHH SO like technically the loop is adding the i-th index to the dict and then whilst going through the loop it checks if target - i-th exists in the dict, because if it does then (so the first index which was added to the dict is there in the dict as well as fulfills the target), then you have your answer, return the original index and the current one since they both add up to target.