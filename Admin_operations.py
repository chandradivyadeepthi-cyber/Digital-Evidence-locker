import connection
import bcrypt
cursor=connection.mydb.cursor()
class admin:
 def dashboard(self):
     query="""SELECT
    (SELECT COUNT(caseID) FROM cases),
    (SELECT COUNT(caseID) FROM cases WHERE status = 'active'),
    (SELECT COUNT(caseID) FROM cases WHERE status = 'inactive'),
    (SELECT COUNT(officer_id) FROM officers),
    (select count(evidence) from evidences)"""
     cursor.execute(query)
     result=cursor.fetchone()
     print("|----------------------------------|")
     print(f"|Total cases|{result[0]}")
     print(f"|Active cases|{result[1]}")
     print(f"|Inactive/closed cases|{result[2]}")
     print(f"|Total officers|{result[3]}")
     print(f"|Total evidences|{result[4]}")
     print("|----------------------------------|")
 def add_officer(self):
    print("~~~~~~~~~~Add Officer~~~~~~~~~~")
    self.name=input("enter name-")
    self.password=input("enter password-").encode()
    self.salt=bcrypt.gensalt(rounds=12)
    self.hashed_password=bcrypt.hashpw(self.password,self.salt)
    self.hashed_password=self.hashed_password.decode()
    self.phone=int(input("enter mobile number-"))
    self.station=input("enter station name-")
    self.rank=input("enter rank[like inspector,constable,DSP]-")
    self.role=input("enter role-")
    self.status=input("enter status[Active/Inactive]-")
    query="""INSERT INTO officers(Name,phone,station,rankh,role,status,password)
    VALUES
    (%s,%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query,(self.name,self.phone,self.station,self.rank,self.role,self.status,self.hashed_password))
    cursor.execute("select max(officer_id) from officers")
    self.off_id,=cursor.fetchone()
    print(f"{self.name} officer added succesfully with id{self.off_id}")
    connection.mydb.commit()
    print("✔✔✔✔✔Officer Added successfully✔✔✔✔✔")
 def update_officer(self):
  try:
      print("~~~~~Update Officer Deatils~~~~~")
      self.id=int(input("enter id of officer to be updated"))
      print("~~~~~~~~~Choose:~~~~~~~~~~~~~")
      print("1.update phone\n2.update station\n3.update rank")
      print("4.update role\n5.update status")
      option=int(input("enter your option"))
      if option==1:
        self.phonenumber=int(input("enter phone number"))
        cursor.execute("update officers set phone=%s where officer_ID=%s",(self.phonenumber,self.id))
      elif option==2:
         self.station=input("enter new station name")
         cursor.execute("update officers set station=%s where officer_ID=%s",(self.station,self.id))
      elif option==3:
          self.rank=input("enter updated rank")
          cursor.execute("update officers set rankh=%s where officer_ID=%s",(self.rank,self.id))
      elif option==4:
          self.role=input("enter role to be updated")
          cursor.execute("update officers set role=%s where officer_ID=%s",(self.role,self.id))
      elif option==5:
          self.status=input("enter status to update")
          if self.status.lower()=="active" or self.status.lower()=="inactive":
            cursor.execute("update officers set status=%s where officer_ID=%s",(self.status,self.id))
          else:
              print("please choose Between active/inactive")
      print("✔✔✔✔✔Details updated successfully✔✔✔✔✔")
  except Exception as e:
        print(e)
  finally:
        connection.mydb.commit()
 def assign_new_case(self):
    print("~~~~~~Assign or register new case~~~~~~")
    self.title=input("enter title of case")
    self.crime_type=input("enter crime type")
    self.dateof=input("enter date of entry(yyyy-mm-dd)")
    self.officer_id=int(input("enter officer id"))
    self.status="registered"
    cursor.execute("select status from officers where officer_id=%s",(self.officer_id,))
    self.result,=cursor.fetchone()
    if self.result.lower()=='active': #checking whether officer is active or Inactive
        cursor.execute("insert into cases (title,crime_type,dateof,officer_Id,status)values(%s,%s,%s,%s,%s)"
        ,(self.title,self.crime_type,self.dateof,self.officer_id,self.status))
        cursor.execute("select max(caseID) from cases")
        print(f"inserted successfully with case_id {cursor.fetchone()}")
        connection.mydb.commit()
        print("✔✔✔✔✔case Registered successfully✔✔✔✔✔")
    else:
        print("❌❌❌❌❌officer is inactive❌❌❌❌❌")
 def search_case(self):
    print("~~~~~~Search case~~~~~~")
    self.case_id=int(input("enter case id"))
    cursor.execute("select * from cases where caseID=%s",(self.case_id,))
    result=cursor.fetchall()
    for i in result:
      print(i[0],"-->",i[1],"-->",i[2],"-->",i[3].strftime("%d-%m-%Y"),"-->",i[4],"-->",i[5])
      print("✔✔✔✔✔✔✔✔✔✔Fetched case succesfully✔✔✔✔✔✔✔✔✔✔")
 def search_officer(self):
    print("~~~~~~~search officer~~~~~~")
    self.officer_id=int(input("enter officer id"))
    cursor.execute("select * from officers where officer_id=%s",(self.officer_id,))
    officer=cursor.fetchall()
    for i in officer:
          print(f"""officer id={i[0]}
                   officer Name:{i[1]}
                   officer phone:{i[2]}
                   station={i[3]}
                   rank={i[4]}
                   role={i[5]}
                   status={i[6]}""")
    print("✔✔✔✔✔✔✔✔✔✔officer Fetched Successfully✔✔✔✔✔✔✔✔✔✔")
 def see_activity_of_officer(self):
    print("~~~~~~~~~~~~~~viewing Officer History~~~~~~~~~~~~~~")
    self.officer_id=int(input("enter officer id to track his history"))
    cursor.execute("select caseId,crime_type,status from cases where officer_id=%s",(self.officer_id,))
    result=cursor.fetchall()
    print("case_id--->crime_type-->status")
    for i in result:
        print(i[0],"-->",i[1],"-->",i[2])
 
    print("✔✔✔✔✔✔✔✔✔✔Officer History Fetched Succcessfully✔✔✔✔✔✔✔✔✔✔")
 def see_chain_of_custody(self):
    self.case_id=int(input("enter case id"))
    query="""select * from transfers where caseID=%s"""
    cursor.execute(query,(self.case_id,))
    result=cursor.fetchall()
    if result is None:
        print("sorry!!!!!!!!!!!not records with such case id")
    else:
         print(f"------CASE ID:{self.case_id}-------------")
         for i in result:
            print("Evidence id:",i[1])
            print("investigating officer id:",i[2])
            print("Trasferred from:",i[3])
            print("recieved by:",i[4])
            print("On Date:",i[5])
            print("Description:",i[6])
            print("--------------------------------")
