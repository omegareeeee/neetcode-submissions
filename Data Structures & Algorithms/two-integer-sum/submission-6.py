class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}
        for i, num in enumerate(nums):
            cur_dif = target - num
            if cur_dif in diff: #Key??
                return [diff[cur_dif], i]
            diff[num] = i
        return []
        