class Solution:
    def secondHighest(self, s: str) -> int:
        largest=-1
        second=-1
        
        for char in s:
            if char.isnumeric():
                num=int(char)

                if num>largest:
                    second=largest
                    largest=num
                elif num > second and num != largest:
                    second = num
        return second
        # num=[]
        # for i in s:
        #     if i.isnumeric():
        #         if int(i) in num:
        #             continue
        #         else:
        #             num.append(int(i))
        # num.sort()
        # if len(num)>1:
        #     return num[len(num)-2]
        # else:
        #     return -1
        