class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        last=sum(nums)
        l=0
        ans=0
        s=0
        max=float('inf')
        for i in range(0,n):
            s+=nums[i]
            l+=1
            left = s // l

            if n - l == 0:
                right = 0
            else:
                right = (last - s) // (n - l)

            find = abs(left - right)
            if find<max:
                max=find
                ans=i
        return ans

        
        