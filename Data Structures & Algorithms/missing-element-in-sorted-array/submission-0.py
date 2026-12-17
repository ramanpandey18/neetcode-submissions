class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        left, right = 0, len(nums) - 1

        def missing(idx):
            return nums[idx] - nums[0] - idx

        if k > missing(right):
            return nums[-1] + (k - missing(right))

        while left < right:
            mid = (left + right) // 2

            if missing(mid) < k:
                left = mid + 1
            else:
                right = mid

        return nums[left - 1] + (k - missing(left - 1))


        