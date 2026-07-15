import mysql.connector
mydb=mysql.connector.connect(
                             host='localhost',
                             username='root',
                             password='divya',
                             database='evidence_locker'
                             )
print(mydb)
