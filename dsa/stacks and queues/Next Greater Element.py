nums=[19,4,2,11,6,5,3,10]
n=len(nums)
ans=[-1]*n
stack=[]
for i in range(n-1,-1,-1):
    while(len(stack)!=0 and nums[i]<=stack[-1]):
        stack.pop()
    if(len(stack)!=0):
        ans[i]=stack[-1]
    stack.append(nums[i])
return ans