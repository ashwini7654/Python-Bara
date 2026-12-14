data="Ashwini867"
print("Data:", data)
if data.isalpha():
    print("The string contains only alphabetic characters.")
else:
    print("The string contains non-alphabetic characters.")
ans=input("Want to convert to alphabetic string? (yes/no): ")
if ans.lower()=="yes":
    data=''.join(filter(str.isalpha, data))
    print("Converted string:", data)    