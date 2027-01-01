class Solution(object):
    def beautifulSubsets(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        self.count=0
        self.check(0,nums,k,{})
        return self.count
    
    def check(self,idx,nums,k,mp):
        if idx==len(nums):
            if len(mp)!=0:
                self.count+=1
            return
        #take
        if (nums[idx]-k) not in mp and (nums[idx]+k) not in mp:
            mp[nums[idx]]=mp.get(nums[idx],0)+1
            self.check(idx+1,nums,k,mp)
            #pop
            mp[nums[idx]]-=1
            if mp[nums[idx]] == 0:
                del mp[nums[idx]]
        self.check(idx+1,nums,k,mp)
            


        