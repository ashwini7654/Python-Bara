# check user 's email is not empty, contains @ and ends with .com
email=input("Please Enter email:").strip()

if " " not in email and "@" in email and email.endswith(".com"):
    print("Email is verified:")
else:
    print("Wrong Email.")    