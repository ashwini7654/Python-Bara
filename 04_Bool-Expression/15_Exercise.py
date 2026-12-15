# check if a username is string, is not None and is longer than 5 characters

username=input("Please enter userName:").strip()

if username is not None and len(username)>5:
    print("Valid UserName")
else:
    print("'Check userName again'")    