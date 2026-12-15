# check if the password is atleast 8 characters lond and does not contain space
password=input("Enter password:")
if len(password)>=8 and " " not in password:
    print("Access granted.")    