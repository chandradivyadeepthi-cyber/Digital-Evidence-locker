Python 3.13.4 (tags/v3.13.4:8a526ec, Jun  3 2025, 17:46:04) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

================== RESTART: C:\project evidencelocker\main.py ==================
<mysql.connector.connection_cext.CMySQLConnection object at 0x00000232C4B3CC20>
~~~~~~~~~~~~Kindly login~~~~~~~~~~~
enter your ID here:11
enter your password:1divya
✔✔✔✔✔✔✔✔Login Successful✔✔✔✔✔✔✔✔
~~~~~~~~~~~~~ADMIN MENU~~~~~~~~~~~~~~
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option1
|----------------------------------|
|Total cases|14
|Active cases|0
|Inactive/closed cases|0
|Total officers|10
|Total evidences|6
|----------------------------------|
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option2
~~~~~~Assign or register new case~~~~~~
enter title of case22 kgs of gold robbery
enter crime typerobberry
enter date of entry(yyyy-mm-dd)2026-07-13
enter officer id19
inserted successfully with case_id (1016,)
✔✔✔✔✔case Registered successfully✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option3
~~~~~~Search case~~~~~~
enter case id1001
1001 --> robbery --> theft --> 04-07-2026 --> 12 --> registered
✔✔✔✔✔✔✔✔✔✔Fetched case succesfully✔✔✔✔✔✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option4
~~~~~~~search officer~~~~~~
enter officer id19
officer id=19
                   officer Name:Kiran Naidu
                   officer phone:9876543218
                   station=Gachibowli 
                   rank=Head Constable
                   role=Officer
                   status=active
✔✔✔✔✔✔✔✔✔✔officer Fetched Successfully✔✔✔✔✔✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option5
~~~~~~~~~~Add Officer~~~~~~~~~~
enter name-venkatesh
enter password-venkatesh123
enter mobile number-34567894
enter station name-bcd station
enter rank[like inspector,constable,DSP]-si
enter role-admin
enter status[Active/Inactive]-active
venkatesh officer added succesfully with id36
✔✔✔✔✔Officer Added successfully✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option6
~~~~~Update Officer Deatils~~~~~
enter id of officer to be updated14
~~~~~~~~~Choose:~~~~~~~~~~~~~
1.update phone
2.update station
3.update rank
4.update role
5.update status
enter your option2
enter new station nametwo town station
✔✔✔✔✔Details updated successfully✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option7
~~~~~~~~~~~~~~viewing Officer History~~~~~~~~~~~~~~
enter officer id to track his history13
case_id--->crime_type-->status
1006 --> protest --> registered
1007 --> natural calamity --> registered
1012 --> accident --> registered
1013 --> murder --> registered
1015 --> robberry --> registered
✔✔✔✔✔✔✔✔✔✔Officer History Fetched Succcessfully✔✔✔✔✔✔✔✔✔✔
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option8
enter case id1001
------CASE ID:1001-------------
Evidence id: 2
investigating officer id: 13
Trasferred from: locker 
recieved by: forensic lab
On Date: 2026-07-08
Description: for test
--------------------------------
Evidence id: 2
investigating officer id: 12
Trasferred from: locker
recieved by: court
On Date: 2026-07-09
Description: moved to court for hearing
--------------------------------
choose:

           1.Dashboard
           2.register case

           3.search by case 

           4.search  by officer

           5.add officer

           6.update officer

           7.see officer history

           8.see chain of custody

           9.logout

enter your option9
↪↪↪↪↪↪↪↪↪↪logging out.......↪↪s↪↪↪↪↪↪↪↪

============================================ RESTART: C:\project evidencelocker\main.py ===========================================
<mysql.connector.connection_cext.CMySQLConnection object at 0x000001913543CC20>
~~~~~~~~~~~~Kindly login~~~~~~~~~~~
enter your ID here:19
enter your password:9divya
✔✔✔✔✔✔✔✔Login Successful✔✔✔✔✔✔✔✔
~~~~~~~~~~~~~OFFICER MENU~~~~~~~~~~~~~~
choose:
      
            1.Add evidence

            2.update evidence status

            3.evidence transfer information

            4.chain of custody

            5.view_my_cases

            6.logout

            
enter your choice1
enter case id1016
~~~~~~~~~~~~~~~~Register Evidence~~~~~~~~~~~~~~~~~~
enter evidencescctv footage
enter Description about evidencestwo mens with mask on faces was found on cctv footage presented infront of house
enter statusinvestigating
Evidence ID: 7 NOTE THIS ID FOR FEATURES REFERENCES
✔✔✔✔✔evidence registered successfully✔✔✔✔✔
Traceback (most recent call last):
  File "C:\project evidencelocker\main.py", line 74, in <module>
    save.add_evidence_activity()
  File "C:\project evidencelocker\activity.py", line 60, in add_evidence_activity
    self.description=f"added evidence for case with caseId {self.officer.case_id}"
AttributeError: 'officer' object has no attribute 'case_id'. Did you mean: 'caseid'?

============================================ RESTART: C:\project evidencelocker\main.py ===========================================
<mysql.connector.connection_cext.CMySQLConnection object at 0x000001B394ECCC20>
~~~~~~~~~~~~Kindly login~~~~~~~~~~~
enter your ID here:19
enter your password:9divya
✔✔✔✔✔✔✔✔Login Successful✔✔✔✔✔✔✔✔
~~~~~~~~~~~~~OFFICER MENU~~~~~~~~~~~~~~
choose:
      
            1.Add evidence

            2.update evidence status

            3.evidence transfer information

            4.chain of custody

            5.view_my_cases

            6.logout

            
enter your choice2
enter case id1001
~~~~~~~~~~~~~Update Evidenece~~~~~~~~~~~~~~
enter evidence id32
enter evidence statusmoved to lab
✔✔✔✔✔evidence status Updated successfully✔✔✔✔✔
choose:
      
            1.Add evidence

            2.update evidence status

            3.evidence transfer information

            4.chain of custody

            5.view_my_cases

            6.logout

            
