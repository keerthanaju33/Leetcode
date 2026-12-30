class Solution(object):
    def sortColors(self, nums):
        l,m=0,0
        n =len(nums)
        h=n-1
        def swap(arr,pos1,pos2):
            arr[pos1],arr[pos2] = arr[pos2],arr[pos1]
        while m<=h:
            if nums[m]==0:
                swap(nums,l,m)
                l+=1
                m+=1
            elif nums[m]==1:
                m+=1
            else:
                swap(nums,m,h)
                h-=1
        
        