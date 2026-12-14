text=" python PROGRAMMING "
print("Before lower:", text)
text=text.lower()
print("After lower:", text)
print("Before upper:", text)
text=text.upper()
print("After upper:", text)

search=" emaIL".lower().strip()
data="EMAIL ".lower().strip()
if search.lower() == data.lower():
    print("Both strings are equal")