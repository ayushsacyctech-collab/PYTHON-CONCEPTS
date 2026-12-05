# # test question 1
# def array(arr):
#     r=len(arr)-1
#     l=0
#     while (l<r):
#         arr[l],arr[r]=arr[r],arr[l]
#         r=r-1
#         l=l+1
#     return arr
# n=int(input("Enter length of array"))
# arr=[]
# for i in range (n):
#     ans=int(input("Enter number of array"))
#     arr.append(ans)
# print (array(arr))

# test question 2
def fibo(a,b,nthterm):
    res=[]
    res.append(a)
    res.append(b)
    temp=0
    for i in range (2,nthterm):
        temp=a+b
        res.append(temp)
        a=b
        b=temp
    return res
a=0
b=1
nthterm=int(input("enter nthterm"))
print (fibo(a,b,nthterm))