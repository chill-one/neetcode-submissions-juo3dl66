class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}


        for idx, num in enumerate(nums):
            t = target - num

            if t in dic:
                return [dic[t], idx]

            dic[num] = idx


        return [-1, -1]