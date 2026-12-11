nums=[67,23,43,24,27]
n=len(nums)

for i in range(1,n):
    chota=i
    while chota>0 and nums[chota]<nums[chota-1]:
        temp=nums[chota]
        nums[chota]=nums[chota-1]
        nums[chota-1]=temp
        chota=chota-1
print(nums)        