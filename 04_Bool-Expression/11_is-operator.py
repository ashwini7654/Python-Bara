x=['a','b','c']
y=['a','b','c']
z=x

print(x==y)
print(x is y)
# is operator compare id not value
print(x is z)

x=10
y=10

print(x==y)
print(x is y)
# because CPython caches small integers (typically -5 to 256) and reuses the same integer object.