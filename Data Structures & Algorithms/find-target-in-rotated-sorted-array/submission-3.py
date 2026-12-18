class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid
        # nums[low] = nums[high] is the cut-off
        # find which part is the target at
        if target <= nums[len(nums)-1]:
            low2 = low
            high2 = len(nums) - 1
        elif target > nums[len(nums)-1]:
            low2 = 0
            high2 = low
        while low2 <= high2:
            mid2 = (low2 + high2) // 2
            if target > nums[mid2]:
                low2 = mid2 + 1
            elif target < nums[mid2]:
                high2 = mid2 - 1
            else:
                return mid2
        return -1