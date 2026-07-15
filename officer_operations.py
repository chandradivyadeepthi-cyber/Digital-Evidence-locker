import connection
cursor=connection.mydb.cursor()
class officer():
    def __init__(self,officer_id):  #getting case id from main module
        self.officer_id=officer_id
    def validating_case_and_officer(self):#checking whether case is found or not before entering to officer operations
        self.caseid=int(input("enter case id"))
        query="""select caseid,officer_id from cases where caseid=%s"""
        cursor.execute(query,(self.caseid,))
        result=cursor.fetchone()
        print(result)
        if result[0]==self.caseid and result[1]==self.officer_id:
            return True
    def add_evidence(self):   
      print("~~~~~~~~~~~~~~~~Register Evidence~~~~~~~~~~~~~~~~~~")
      try:
        self.evidence=input("enter evidences")
        self.description=input("enter Description about evidences")
        self.status=input("enter status")
        cursor.execute("""insert into evidences(caseId,evidence,description,locker_id,status)
                     values(%s,%s,%s,%s,%s)""",(self.caseid,self.evidence,self.description,self.caseid,self.status))
        connection.mydb.commit()
        print("Evidence ID:", cursor.lastrowid,"NOTE THIS ID FOR FEATURES REFERENCES")
        print("✔✔✔✔✔evidence registered successfully✔✔✔✔✔")
      except Exception as e:
           print(e)
    def update_evidence_status(self):
        print("~~~~~~~~~~~~~Update Evidenece~~~~~~~~~~~~~~")
        self.evidence_id=int(input("enter evidence id"))
        self.status=input("enter evidence status")
        cursor.execute("""UPDATE evidences
              set status = %s
             where  caseid=%s and evidence_id=%s""",(self.status,self.caseid,self.evidence_id))
        connection.mydb.commit()
        print("✔✔✔✔✔evidence status Updated successfully✔✔✔✔✔")
    def evidence_transfer_information(self):
        print("~~~~~~~~~~~~~evidence transfer information~~~~~~~~~~~~~~")
        self.evidence_id=int(input("enter evidence id"))
        self.off_id=input("enter investigating officer_id ")
        self.fromm=input("transferred from")
        self.to=input("enter transfered to")
        self.date=input("enter date")
        self.remarks=input("enter description")
        query="""insert into transfers(caseId,evidence_id,investigating_officer_id,transferred_from,transferred_to,date,description)
              values(%s,%s,%s,%s,%s,%s,%s)"""
        cursor.execute(query,(self.caseid,self.evidence_id,self.off_id,self.fromm,self.to,self.date,self.remarks))
        connection.mydb.commit()
        print("✔✔✔✔✔evidence transfer information saved successfully✔✔✔✔✔")
    def chain_of_custody(self):
        query="""select * from transfers where caseID=%s"""
        cursor.execute(query,(self.caseid,))
        result=cursor.fetchall()
        print(f"------CASE ID:{self.caseid}-------------")
        for i in result:
            print("Evidence id:",i[1])
            print("investigating officer id:",i[2])
            print("Trasferred from:",i[3])
            print("recieved by:",i[4])
            print("On Date:",i[5])
            print("Description:",i[6])
            print("--------------------------------")
            
    def view_my_cases(self):
        cursor.execute("""select caseID,title,dateof,status from cases where officer_id=%s""",(self.officer_id,))
        result=cursor.fetchall()
        for i in result:
            print("--------------------------------")
            print("CASEID:",i[0])
            print("TITLE:",i[1])
            print("DATE:",i[2])
            print("STATUS:",i[3])
            print("----------------------------------")
        
