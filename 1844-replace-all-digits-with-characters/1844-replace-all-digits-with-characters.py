class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        ans=""
        for i in range(0,len(s),2):
            ch1=s[i]
            ans+=ch1
            if((i+1)<len(s)):
              ch2=chr(ord(ch1)+int(s[i+1]))
              ans+=ch2
            
        return ans
        