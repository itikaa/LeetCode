class Solution(object):
    def maxStrength(self, nums):
        if len(nums) == 1:
            return nums[0]

        self.m = float('-inf')
        self.find(0, 1, nums, False)

        return self.m

    def find(self, id, mul, nums, picked):
        if id == len(nums):
            if picked:
                self.m = max(self.m, mul)
            return

        # pick
        self.find(id+1, mul*nums[id], nums, True)

        # not pick
        self.find(id+1, mul, nums, picked)