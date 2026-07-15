import connection
cursor=connection.mydb.cursor()
class savingData:
    def __init__(self,role,officer_id,admin_obj,officer_obj):
       self.role=role
       self.officer_id=officer_id
       self.admin=admin_obj
       self.officer=officer_obj
    def cursor(self,values):
        self.values=values
        cursor.execute("""insert into LoginActivity(officer_id,role,action,table_name,record_id,description)
                       values(%s,%s,%s,%s,%s,%s)""",values)
    def login_activity(self):
        values=(self.officer_id,self.role,'Login','-','00','login into digital evidence locker')
        self.cursor(values)
        connection.mydb.commit()
    def logout_activity(self):
        values=(self.officer_id,self.role,'Logout','-','00','log out from digital evidence locker')
        self.cursor(values)
        connection.mydb.commit()
    def activity_after_dashboard(self):
        values=(self.officer_id,self.role,'Dashboard','-','00','just viewed dashboard')
        self.cursor(values)
        connection.mydb.commit()
    def new_case_activity(self):
        self.description=f"assigned new case to officer id{self.admin.officer_id}"
        values=(self.officer_id,self.role,'Assign','cases',self.admin.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def search_case_activity(self):
        values=(self.officer_id,self.role,'search','cases',self.admin.case_id,'searched case ')
        self.cursor(values)
        connection.mydb.commit()
    def search_officer_activity(self):
        self.description=f"searched for officer id{self.admin.officer_id}"
        values=(self.officer_id,self.role,'search','officer',self.admin.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def add_officer_activity(self):
        self.description=f"assigned new case to officer id{self.admin.officer_id}"
        values=(self.officer_id,self.role,'added','officer',self.admin.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def update_officer_activity(self):
        self.description=f"updated officer deatls with id{self.admin.officer_id}"
        values=(self.officer_id,self.role,'updated','officers',self.admin.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def officer_history_activity(self):
        self.description=f"Fetched officer details with ID{self.admin.officer_id}"
        values=(self.officer_id,self.role,'search','cases',self.admin.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def chain_of_custody_activity(self):
        self.description=f"viewed chain of custody for case id {self.admin.case_id}"
        values=(self.officer_id,self.role,'search','cases',self.admin.case_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def add_evidence_activity(self):
        self.description=f"added evidence for case with caseId {self.officer.caseid}"
        values=(self.officer_id,self.role,'add','evidences',self.officer.caseid,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def update_evidence_activity(self):
        self.description=f"updated evidence status of evidence Id:{self.officer.evidence_id} to status:{self.officer.status}"
        values=(self.officer_id,self.role,'updated','evidences',self.officer.evidence_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def evidence_transfers_activity(self):
        self.description=f"evidence Transferred from {self.officer.fromm} TO {self.officer.to}"
        values=(self.officer_id,self.role,'Transfer','Transfers',self.officer.evidence_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def view_my_case_activity(self):
        self.description=f"viewed case status with officer id{self.officer.officer_id}"
        values=(self.officer_id,self.role,'viewed','cases',self.officer_id,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def warning(self):
        self.description=f"attempt to login into with wrong credentials"
        values=(self.officer_id,self.role,"Error","Error",00,self.description)
        self.cursor(values)
        connection.mydb.commit()
    def chain_of_custody_activity_officer(self):
        self.description=f"viewed chain of custody for case id {self.officer.caseid}"
        values=(self.officer_id,self.role,'search','cases',self.officer.caseid,self.description)
        self.cursor(values)
        connection.mydb.commit()
   
