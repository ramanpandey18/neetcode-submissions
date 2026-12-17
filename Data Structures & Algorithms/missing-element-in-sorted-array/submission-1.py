class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        n = len(nums)
        left, right = 0, n - 1

        while left < right:
            mid = right - (right - left) // 2
            if (nums[mid] - nums[0]) - mid < k:
                left = mid
            else:
                right = mid - 1

        return nums[0] + k + left
        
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


        