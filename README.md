# 🔐 Digital Evidence Locker

A secure role-based Evidence Management System developed using **Python** and **MySQL**. The application is designed to help law enforcement agencies efficiently manage criminal case evidence while maintaining a complete chain of custody.

---

## 📌 Project Overview

Digital Evidence Locker is a console-based application that allows administrators and investigating officers to securely manage cases and evidence.

The system maintains accountability by recording every evidence transfer, preventing unauthorized access, and keeping a permanent history of evidence movement.

This project was developed to simulate a real-world evidence management system used by police departments.

---

## 🚀 Features

### 👤 Authentication
- Secure Login System
- Password Hashing using bcrypt
- Role-Based Access Control (Admin & Officer)

### 👮 Admin Module
- Add New Officers
- Update Officer Information
- Remove Officers
- View Officer Details
- Register Criminal Cases
- Assign Cases to Officers
- View Dashboard Statistics
- View Chain of Custody
- Activity Monitoring

### 👮 Officer Module
- View Assigned Cases
- Register Evidence
- Update Evidence Status
- Transfer Evidence
- View Chain of Custody
- Search Evidence

### 📂 Evidence Management
- Evidence Registration
- Evidence Status Tracking
- Evidence Transfer History
- Permanent Chain of Custody

### 📊 Activity Logging
- Login Activity
- Logout Activity
- Officer Activities
- Admin Activities
- Evidence Transfer Logs

---

## 🛠️ Technologies Used

- Python
- MySQL
- mysql-connector-python
- bcrypt
- Object-Oriented Programming (OOP)

---

## 🗄️ Database Tables

- Officers
- Cases
- Evidences
- Transfers
- Activity_Log

---

## 🔒 Security Features

- Password Hashing using bcrypt
- Role-Based Authentication
- Foreign Key Constraints
- Data Validation
- Permanent Transfer History
- Evidence cannot be deleted once registered

---

## 📁 Project Structure

```
DigitalEvidenceLocker/

│── main.py
│── connection.py
│── authentication.py
│── admin_operations.py
│── officer_operations.py
│── activity.py
│── checkaccess.py
│── README.md
```

---

## ⚙️ Workflow

```
User Login
     │
     ▼
Authentication
     │
     ▼
Role Identification
     │
 ┌──────────────┐
 │              │
 ▼              ▼
Admin Menu   Officer Menu
 │              │
 ▼              ▼
Database Operations
 │
 ▼
Activity Logging
```

---

## 📌 Database Relationships

```
Officer
   │
   │ 1
   │
   ▼
Cases
   │
   │ 1
   │
   ▼
Evidence
   │
   │ 1
   │
   ▼
Transfers
```

---

## 🎯 Objectives

- Secure evidence management
- Maintain complete chain of custody
- Prevent unauthorized access
- Record every evidence transfer
- Improve accountability
- Provide activity monitoring

---

## 📷 Future Improvements

- GUI using Tkinter or PyQt
- QR Code / Barcode support
- Evidence Image Upload
- PDF Report Generation
- Email Notifications
- Search Filters
- Backup & Restore
- Dashboard Graphs
- Multi-Station Support

---

## 💡 Learning Outcomes

This project helped in understanding:

- Object-Oriented Programming
- Python Modules
- MySQL Database Design
- Foreign Keys
- Password Hashing
- SQL Queries
- Activity Logging
- Role-Based Access Control
- Database Relationships

---

## 👩‍💻 Author

**Divya Deepthi Chandra**

Bachelor of Computer Applications (BCA)

Python | MySQL | Object-Oriented Programming

---

## ⭐ Project Status

✔ Completed (Core Features)

🚀 Future Enhancements Planned# Digital-Evidence-locker
Role-Based Digital Evidence Locker using Python &amp; MySQL with bcrypt authentication, evidence tracking, chain of custody, and activity logging.
