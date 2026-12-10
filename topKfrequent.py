def Kfrequent(arr,k):
    dict={}
    res=[]
    for num in arr :
        if num in dict :
            dict[num] += 1
        else:
            dict[num] = 1
    for i in range (k):
        max_value = 0
        max_key = 0
        for num in dict :
            if dict[num] > max_value :
                max_value = dict[num]
                max_key = num 
        res.append(max_key)
        del dict[max_key]
    return res

arr=[1,1,1,2,3,3,3,2,4,3]
k=int(input("Enter a number :"))
print (Kfrequent(arr,k))