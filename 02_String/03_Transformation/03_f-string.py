name="Ashwini chourasiya"
age=25
is_student=True
# old way of formatting string
print("My name is " + name + ". I am " + str(age) + " years old. Am I a student? :" + str(is_student))
# new way of formatting string using f-string
print(f"My name is {name}. I am {age} years old. Am I a student? :{is_student}")