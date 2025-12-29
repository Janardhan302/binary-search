def search(nums,target):
        n=len(nums)
        idx=-1
        low,high=0,n-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]==target:
                idx=mid
                high=mid-1
            elif nums[mid]<target:
                low=mid+1
            else:
                high=mid-1
        return idx  
nums=[1,2,4,3,5,7,8]
target=5
print(search(nums,target))

        