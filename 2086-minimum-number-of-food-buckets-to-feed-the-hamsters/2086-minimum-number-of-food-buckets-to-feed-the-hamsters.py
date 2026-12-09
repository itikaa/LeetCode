class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        i=0
        n=len(hamsters)
        count=0
        
        while i<n:
            if hamsters[i]=='H':
             if i+1<n and hamsters[i+1]=='.':
                count+=1
                i+=3 #skip i+2
             elif i-1>=0 and hamsters[i-1]=='.':
                count+=1
                i+=1
             else:
                return -1
            else:
                i+=1
        return count

                

            
        