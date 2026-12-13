date="2023-10-15"
print("Before replace:", date)
date=date.replace("-", "/")
print("After replace:", date)
price="$100.24"
print("Before replace:", price)
price=price.replace("$", "").replace(".", "")
print("After replace:", price)