url="datawithbaraa.com"
print("info@",url)
print("support@",url)
print("www.",url)
print()
# , adds a space between values so use + to avoid space

print("info@" + url)
print("support@" + url)
print("www." + url)
print()

# f string is used to avoid + and , and it is more readable
print(f"info@{url}")
print(f"support@{url}")
print(f"www.{url}")