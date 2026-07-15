import connection
import bcrypt
cursor=connection.mydb.cursor()
def login():
  print("~~~~~~~~~~~~Kindly login~~~~~~~~~~~")
  id=int(input("enter your ID here:"))
  cursor.execute("""SELECT role,officer_id,password FROM officers
                 WHERE officer_id=%s""",
       (id,))
  result=cursor.fetchone()
  if result is None:
    print("Officer is not found")
    return None,00
  role=result[0]
  officer_id=result[1]
  saved_password=result[2]
  password=input("enter your password:")
  if bcrypt.checkpw(
                    password.encode(),
                    saved_password.encode()):
        print("✔✔✔✔✔✔✔✔Login Successful✔✔✔✔✔✔✔✔")
        return role,officer_id
  else:
    print("❌❌❌Wrong password please check your password❌❌❌")
    return None,00
