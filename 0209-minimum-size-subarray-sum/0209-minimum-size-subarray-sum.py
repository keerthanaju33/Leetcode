class Solution(object):
    def minSubArrayLen(self, target, nums):
        l=0
        total=0
        min_len=float('inf')
        n=len(nums)
        for r in range(n):
            total+=nums[r]

            while total>=target:
                length = r-l+1
                min_len=min(min_len,length)
                total-=nums[l]
                l+=1

        if min_len == float('inf'):
            return 0
        return min_len
        