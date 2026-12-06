class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freq = Counter(nums)
        return all(count % 2 == 0 for count in freq.values())

        # freq = {}
        # for num in nums:
        #     freq[num] = freq.get(num, 0) + 1
        # for count in freq.values():
        #     if (count % 2) != 0:
        #         return False
        # return True
