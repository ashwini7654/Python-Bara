mob="7633008753ADJH"
print("Mobile Number:", mob)
if mob.isnumeric():
    print("The string contains only numeric characters.")
else:
    print("The string contains non-numeric characters.")

ans=input("Want to convert to numeric string? (yes/no): ")
if ans.lower()=="yes":
    mob=''.join(filter(str.isnumeric, mob))
    print("Converted string:", mob)     
else:
    print("No conversion performed.")