class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i=0
        for word in words:
            if len(word)>len(s)-i:
                return False
            for ch in word:
                if s[i]!=ch:
                    return False
                i+=1
            if i==len(s):
                return True
        return False
            

        