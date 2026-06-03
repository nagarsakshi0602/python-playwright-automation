
class Users:
    def __init__(self):
        print(f"Into users class")

    def display(self):
        return self.username

    def login(self, username, password):

        return f"Logging in {username}"

if __name__ == "__main__":
    users = [{"username" : "test1", "password" : "123"}, {"username": "Sakshi", "password" : "test1"}]

    us = Users()
    for user in users:
        print(us.login(user["username"], user["password"]))
