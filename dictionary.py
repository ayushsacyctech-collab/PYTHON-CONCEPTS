student={}
for i in range (3):
    name=input("Enter student name: ")
    marks=int(input("Enter Marks: "))
    if name in student :
        print ("Student name already exist")
    else:
        student[name]=marks
print ("--------Marks update--------")
whose=input("Enter student key: ")
option=int(input("Enter digit 0 to add and 1 to substract: "))
while option != 1 or option != 0:
    if option==0 :
        update=int(input("Enter Marks to add: "))
        student[whose]+=update
        print (student)
    elif option == 1 :
        update=int(input("Enter Marks to substract: "))
        student[whose]-=update
        print (student)
    else:
        print ("Try Again!!!")
    option=int(input("Enter digit 0 to add and 1 to substract: "))
  
print ("--------delete-----------")
option=int(input("Enter 0 to delete student and 1 for not  "))
while option != 1 or option != 0:
    if option==0 :
        delete=input("Enter student name: ")
        student.pop(delete)
        print (student)
    elif option==1 :
        print (student)
    else:
        print ("please enter correct digit")
    option=int(input("Enter 0 to delete student and 1 for not  "))
print ("--------Marks Compare--------")
greater=0
for key,values in student.items():
    if values > greater :
        greater=values
print("Greatest mark",greater)