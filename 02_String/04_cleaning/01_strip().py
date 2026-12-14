# The lstrip() method in Python is used to remove leading whitespace characters (spaces, tabs, newlines) from the beginning of a string. It does not affect trailing whitespace or whitespace in the middle of the string.
text=" Engineering"
print("Before strip:", text)
text=text.lstrip()
print("After lstrip:", text)
# The rstrip() method in Python is used to remove trailing whitespace characters (spaces, tabs, newlines) from the end of a string. It does not affect leading whitespace or whitespace in the middle of the string.
text="Engineering "
print("Before strip:", text)
text=text.rstrip()
print("After rstrip:", text)
# The strip() method in Python is used to remove leading and trailing whitespace characters (spaces, tabs, newlines) from a string. It does not affect whitespace in the middle of the string.
text=" Engineering "
print("Before strip:", text)
text=text.strip()
print("After strip:", text)


text="###### Engineering ###"
print("Before strip:", text)
text=text.strip("#")
print("After strip:", text)