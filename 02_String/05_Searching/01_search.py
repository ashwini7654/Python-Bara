# startswith() - checks if the string starts with the specified prefix
mob="+91 7633008753"
if mob.startswith("+91"):
   print("This is an Indian mobile number.")

# endswith() - checks if the string ends with the specified suffix
email="ashwini@gmail.com"
if email.endswith("@gmail.com"):
      print("This is a Gmail address.")

# in operator - checks if a substring exists within a string
urlapi="https://api.openai.com/v1/completions"
if "api" in urlapi:
    print("This is an API URL.")
