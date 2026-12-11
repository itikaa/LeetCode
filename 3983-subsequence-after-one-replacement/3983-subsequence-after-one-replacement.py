class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n=len(s)
        m=len(t)
        if n>m:
            return False

        prefix=[m]*n
        j=0
        for i in range(n):
            ch=s[i]
            while j<m and t[j]!=ch:
                j+=1
            if j==m:
                break
            prefix[i]=j
            j+=1
        
        suffix=[-1]*n
        j=m-1
        for i in range(n-1,-1,-1):
            ch=s[i]
            while j>=0 and t[j]!=ch:
                j-=1
            if j<0:
                break
            suffix[i]=j
            j-=1

        # base; already a subsequence without any replacement
        if prefix[n - 1] != m:
            return True
        for k in range(n):
            # read the value of previous cell in pref
            left_bound = prefix[k - 1] if k > 0 else -1

            # read the value of next cell
            right_bound = suffix[k + 1] if k + 1 < n else m
        
            # stop; need at least one index in t strictly between left_bound and right_bound
            if left_bound + 1 < right_bound:
                return True

        return False

            
            



        