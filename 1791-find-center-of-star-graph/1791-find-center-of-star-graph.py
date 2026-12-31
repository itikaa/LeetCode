class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        degree={}
        for u,v in edges:
            degree[u]=degree.get(u,0)+1
            degree[v]=degree.get(v,0)+1

        for node,deg in degree.items():
            if deg==len(edges):
                return node
        return -1
        