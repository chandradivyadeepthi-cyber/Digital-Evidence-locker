import connection
from activity import *
from Admin_operations import *
from officer_operations import officer
from checkaccess import *
role,officer_id=login()
cursor=connection.mydb.cursor()
admin_obj=admin()
officer_obj=officer(officer_id)
save=savingData(role,officer_id,admin_obj,officer_obj)
if role:
 if role.lower()=="admin": 
    save.login_activity()
    print("~~~~~~~~~~~~~ADMIN MENU~~~~~~~~~~~~~~")
    while True:
     print("""choose:\n
           1.Dashboard
           2.register case\n
           3.search by case \n
           4.search  by officer\n
           5.add officer\n
           6.update officer\n
           7.see officer history\n
           8.see chain of custody\n
           9.logout\n""")
     option=int(input("enter your option"))
     if option==1:
       admin_obj.dashboard()
       save.activity_after_dashboard()
     elif option==2:
        admin_obj.assign_new_case()
        save.new_case_activity()
     elif option==3:
         admin_obj.search_case()
         save.search_case_activity()
     elif option==4:
         admin_obj.search_officer()
         save.search_officer_activity()
     elif option==5:
          admin_obj.add_officer()
          save.add_officer_activity()
     elif option==6:
          admin_obj.update_officer()
          save.update_officer_activity()
     elif option==7:
          admin_obj.see_activity_of_officer()
          save.officer_history_activity()
     elif option==8:
         admin_obj.see_chain_of_custody()
         save.chain_of_custody_activity()
     elif option==9:
          save.logout_activity()
          print("↪↪↪↪↪↪↪↪↪↪logging out.......↪↪s↪↪↪↪↪↪↪↪")
          break
     else:
          print("pease enter valid choice")
 elif role.lower()=='officer':
   save.login_activity()
   print("~~~~~~~~~~~~~OFFICER MENU~~~~~~~~~~~~~~")
   permission=officer_obj.validating_case_and_officer()
   while permission:  
     print("""choose:\n      
            1.Add evidence\n
            2.update evidence status\n
            3.evidence transfer information\n
            4.chain of custody\n
            5.view_my_cases\n
            6.logout\n
            """)
     option=int(input("enter your choice"))
     if True: 
      if option==1:
              officer_obj.add_evidence()
              save.add_evidence_activity()
      elif option==2:
               officer_obj.update_evidence_status()
               save.update_evidence_activity()
      elif option==3:
                officer_obj.evidence_transfer_information()
                save.evidence_transfers_activity()
      elif option==4:
                officer_obj.chain_of_custody()
                save.chain_of_custody_activity_officer()
      elif option==5:
             officer_obj.view_my_cases()
             save.view_my_case_activity()
      elif option==6:
             save.logout_activity()
             print("logging out...........")
             break
      else:
          print("❌❌❌❌❌please enter valid option❌❌❌❌❌")
   else:
       print("❌❌❌❌❌you dont have access to this case❌❌❌❌❌")
 elif role=='volunteer' or role=='department worker':
    save.warning()
    print("❌❌❌❌❌you dont have any permission for access❌❌❌❌❌") #prints when role is not admin and officer


