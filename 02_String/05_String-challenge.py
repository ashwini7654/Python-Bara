data="968-Maria, (Data Scientist),, 25y  "
data=data.strip()
data=data.split(",")
print("Data:", data)
name=data[0].strip()
name=name[4:9]

print("Name:", name)

age=data[3].strip()
age=age[:-1]
print("Age:", age)

role=data[1].strip()
role=role[1:-1]
print("Role:", role)
