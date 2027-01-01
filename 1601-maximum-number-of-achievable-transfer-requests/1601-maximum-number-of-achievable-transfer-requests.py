class Solution(object):
    def maximumRequests(self, n, requests):
        """
        :type n: int
        :type requests: List[List[int]]
        :rtype: int
        """
        self.ans=0
        transfer=[0]*n
        self.check(0,0,transfer,requests)
        return self.ans

    def check(self,idx,count,transfer,requests):
        if idx==len(requests):
            if all(i==0 for i in transfer):
                self.ans=max(self.ans,count)
            return
        #pick
        transfer[requests[idx][0]]-=1
        transfer[requests[idx][1]]+=1
        self.check(idx+1,count+1,transfer,requests)
        #backtrack
        transfer[requests[idx][0]]+=1
        transfer[requests[idx][1]]-=1
        self.check(idx+1,count,transfer,requests)



        