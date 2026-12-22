class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        sorted_asc = dict(sorted(freq.items(), key=lambda item: item[1]))
        values=list(sorted_asc.values())
        if len(values)<=k:
            return 0
        else:
            return sum(values[:len(freq)-k])


        