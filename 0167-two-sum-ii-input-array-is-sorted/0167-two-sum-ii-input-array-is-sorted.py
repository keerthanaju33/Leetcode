class Solution(object):
    def twoSum(self, num, tar):
        l=0
        r=len(num)-1
        
        while l<r:
            total = num[l] + num[r]
            if total < tar:
                l+=1
            elif total > tar:
                r-=1
            else:
                return[l+1,r+1]