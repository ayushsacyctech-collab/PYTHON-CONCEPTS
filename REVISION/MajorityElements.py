def dictionary(arr) :
    dict = {}
    for num in arr :
        if  num in dict :
            
            dict [num] += 1
        else:
            dict [num] = 1
    greatest = 0
    ans = 0
    for key, values in dict.items():
        if values > greatest:
            greatest = values
            ans = key

    return [ans, greatest]

arr =[1,1,1,2,2,2,3,3,3,3,2]
print(dictionary(arr))