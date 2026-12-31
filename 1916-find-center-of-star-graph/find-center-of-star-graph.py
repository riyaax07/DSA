class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in range(0,len(edges)):
            if edges[0][0]in edges[1]:
                return edges[0][0]
            else:
                return edges[0][1]
        