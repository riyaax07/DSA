class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for i in bulbs:
            freq[i]=freq.get(i,0)+1
        r=[]
        for j in freq:
            if freq[j]%2!=0:
                r.append(j)
        r.sort()
        return r
        