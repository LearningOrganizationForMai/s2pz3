from connection import ChangeDB

db = ChangeDB()
db.connect()

db.create("users456", ["name", "email"], ["Иван", "ivan@mail.ru"])

users = db.read("users456")
print(users)

user = db.read("users456", condition="id = %s", params=[1])
print(user)

db.update("users456", {"name": "Петя"}, "id = %s", [1])

db.delete("users456", "id = %s", [1])

db.disconnect()