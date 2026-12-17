class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = nums + [0] * n
        print(len(arr))
        for i in range(n):
            arr[i + n] = nums[i]
        return arr
