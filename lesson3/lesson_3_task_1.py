from user import User

def get_full_name(user):
    return f"name: {user.first_name} {user.last_name}"

my_user = User("Дарья", "Воронцова")
print(my_user.first_name)
print(my_user.last_name)
print(get_full_name(my_user))