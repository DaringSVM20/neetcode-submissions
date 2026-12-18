class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # First order of business, make a set so only unique elements are calculated.
        # We can just input all elements into the set and have it store unique elements.

        nums_set = set(nums)
        longest = 0

        # We only need to find out the start of the consecutive sequence.
        # If n-1 doesn't exist in the set, n is the start.
        # From every start, walk upward until you hit the end.

        for num in nums_set:
            if num - 1 not in nums_set:
                start = num
                cur = start
                length = 1

                while cur + 1 in nums_set:
                    cur += 1
                    length += 1

                longest = max(longest, length)

        return longest