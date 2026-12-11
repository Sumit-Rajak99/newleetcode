# bubble sort

nums=[34,5,6,68,7]

n = len(nums)
for i in range(n):
    for j in range(i,n-i-1):
        if nums[j]>nums[j+1]:
            temp=nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp
print(nums)            

