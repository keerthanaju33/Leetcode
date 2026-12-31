class Solution(object):
    def findMaxAverage(self, nums, k):
        n=len(nums)
        window_sum=sum(nums[:k])
        window_avg=window_sum/float(k)
        max_avg=window_avg
        for r in range(k,n):
            window_sum+=nums[r]
            window_sum-=nums[r-k]
            window_avg=window_sum/float(k)
            max_avg=max(window_avg,max_avg)
        return max_avg