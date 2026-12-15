print("o" in "python")
print("O" in "python")
# case sensitive
print("f" not in "python")

print(2 in [1,2,3])
print(5 in [1,2,3])
print(5  not in [1,2,3])


# security check :ensure that domain is not banned
domain="@gmail.com"
banned_domain=["spam.com","fake.org","bot.net"]
print("security check:",domain not in banned_domain)