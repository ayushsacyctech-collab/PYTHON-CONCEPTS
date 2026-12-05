fruits={}
for i in range (3):
    e=int(input("enter a number :"))
    name=input("enter fruit name: ")
    fruits[e]=name

delete = int(input("Enter a Key to delete: "))
fruits.pop(delete)
print (fruits) 

