class UserProfile:
    def __init__(self,name, email, role):
        self.name = name
        self.email = email
        self.role = role

user1 = UserProfile("Nuraiym", "nuraitasybek17@gmail.com", "user")
print("Бастапқы: ", user1.name, user1.email, user1.role)

user2 = UserProfile(user1.name, user1.email,"admin" )
print("Жаңа объект: ", user2.name, user2.email, user2.role)