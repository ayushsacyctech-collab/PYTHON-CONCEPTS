# #TEST QUESTION 1
# def array(arr,target):
#     n = len(arr) 
#     sum = 0
#     res = []
#     for i in range (n):
#         sum = arr[i] + target
#         res.append(sum)
#     return res
# n=int(input("Enter length of array:"))
# arr=[]
# target=int(input("Enter a num to sum:"))
# for i in range (n):
#     ans=int(input("enter as numnber:"))
#     arr.append(ans)
# print (array(arr,target))
#test question 2
def array(arr):
    n=len(arr)
    res=[]
    for i in range (n):
        count=0
        if (arr[i]<2):
            continue 
        for j in range(1,arr[i]+1):
            if (arr[i]%j==0):
                count+=1
        if (count == 2):
            res.append(arr[i])
    return res
n=int(input("Enter length of array:"))
arr=[]
for i in range (n):
    ans=int(input("enter number OF ARRAY:"))
    arr.append(ans)
print (array(arr))