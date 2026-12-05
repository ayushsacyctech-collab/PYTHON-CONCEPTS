n=int(input("Enter length of array: "))
arr=[]
greater=0
res={}
for i in range (n):
    ans=int(input("enter number of array: "))
    arr.append(ans)
for a in range (n):
    if arr[a] in res :
        res[arr[a]]+=1
    else:
        res[arr[a]]=1
for key,values in res.items():
    if values > greater :
        greater=values
print ("Greatest",greater)