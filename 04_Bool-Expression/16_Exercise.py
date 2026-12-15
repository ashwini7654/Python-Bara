# Check if the user is either an admin or a moderator,
# and either ther are not banned or they have verified their email
role = input("Enter your role: ").lower()
is_banned = input("Are you banned? (yes/no): ").lower()
email_verified = input("Is your email verified? (yes/no): ").lower()

if (role == "admin" or role == "moderator") and (is_banned == "no" or email_verified == "yes"):
    print("Access Granted")
else:
    print("Access Denied")