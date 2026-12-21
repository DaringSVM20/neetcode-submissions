class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Numbers are 1-indexed, so they start from 1 not zero.
        # Can't use a dict.
        # Okay since they are sorted I take a pointer to the array from the left and another from the right, keep adding them and moving towards the target, since there is only one correct solution.
        l = 0
        r = len(numbers) - 1
        while l < r:
            total = numbers[l] + numbers[r]
            if total == target:
                return [l+1, r+1]
            elif total > target:
                r -= 1
            else:
                l += 1