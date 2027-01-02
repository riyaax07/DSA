class Solution:
    def secondHighest(self, s: str) -> int:
        num=[]
        for i in s:
            if i.isnumeric():
                if int(i) in num:
                    continue
                else:
                    num.append(int(i))
        num.sort()
        if len(num)>1:
            return num[len(num)-2]
        else:
            return -1
        