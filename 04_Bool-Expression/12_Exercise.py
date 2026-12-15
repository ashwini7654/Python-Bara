# check if a user's name is not empty  and age is greater or equal to 18
name=input("Enter user's name:")
age=int(input("Enter user's age:"))

if name is not "" and age>=18:
    print(name,"can enter to party")
else:
    print("Sorry you can not Enter")    