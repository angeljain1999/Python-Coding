Q4. Move all zeros present in an array to the end

nums=[1,10,0,1,0,3,0,0,40,0,8,0] 
l1=[]
l2=[]
l3=[]
for i in nums:
    if i ==0:
        l1.append(i)
    else:
        l2.append(i)
l3=l2+l1
l3
