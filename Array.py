num=int(input("Enter  a  number:"))
arr=[]
for i in range (num):
    data = int(input("Select Datatype | 1: integer or 0: String"))
    if (data == 1):
        ans=int(input("enter a number:"))
    else:
        ans=input("enter a String:")
        
    arr.append(ans) 
    
print (arr)
for i in range(len(arr)):
    print(arr[i])