Q3. Find the maximum product of two integers in an array

num=[-5,-9,0,8,20]
num1=sorted(num)
if num1[0]*num1[1] >num1[-1]*num1[-2]:
    print("Max is =",(num[0],num[1]))
else:
    print("Max is =",(num[-1],num[-2]))
