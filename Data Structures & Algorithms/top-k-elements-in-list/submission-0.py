class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Okay so we run a loop which adds to a dict, and we output keys whose values > k
        # After adding to the dict, we SORT the keys by values in descending order and then output the top k keys.

        # First we make the loop and dict system
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        ranked = sorted(counts, key=counts.get, reverse=True)
        return ranked[:k]