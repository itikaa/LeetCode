class Solution(object):
    def subsetXORSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sum=0
        return self.find(0,sum,nums)
    

    def find(self,id,sum,nums):
        if id==len(nums):
            return sum
        #pick
        include=self.find(id+1,sum^nums[id],nums)
        #not pick
        exclude=self.find(id+1,sum,nums)
        return include+exclude




        