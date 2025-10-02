# SmartHR – Employee Attendance, Leave & Payroll Management System

SmartHR is a **Django-based HR Management System** designed to handle employee attendance, leave requests, payroll generation, and reporting.  
This project is ideal for small to mid-size organizations that need an easy-to-use HR tool.

---

## 🚀 Features
- **Authentication System**
  - User Registration & Login
  - Roles: `Admin`, `HR`, `Employee`
- **Attendance**
  - Employees can mark attendance (Check-In, Check-Out, Remarks)
  - Admin/HR can view and manage attendance records
- **Leave Management**
  - Employees can apply for leave
  - Admin/HR can approve or reject leave requests
- **Payroll**
  - Define salary structure for employees
  - Generate monthly payroll
  - Employees can view payroll history
- **Reports**
  - Employee Reports: Attendance summary, Leave summary, Payroll history
  - Admin/HR Reports: Global attendance, leave, and payroll stats
- **Access Control**
  - Role-based permissions for Admin, HR, and Employees
  - Unauthorized users see an `Access Denied` page
- **Beautiful UI**
  - Bootstrap 5 integrated
  - Responsive design with gradient backgrounds and styled forms/tables

---

## 🛠️ Tech Stack
- **Backend:** Django 4.x
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Database:** SQLite (default), can be changed to PostgreSQL/MySQL
- **Authentication:** Django Auth System
- **Other:** Django Messages, Role-based Access

---

## 📂 Project Structure

```
SmartHR/
│── accounts/                # User registration, login, roles
│── attendance/              # Attendance models, forms, views
│── leave/                   # Leave requests, approval/rejection
│── payroll/                 # Salary structure & payroll generation
│── reports/                 # Employee & Admin/HR reports
│── templates/               # HTML templates for all modules
│── static/                  # CSS/JS (Bootstrap included)
│── smarthr/                 # Project settings, urls, wsgi
│── manage.py
```

---

## ⚙️ Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/smarthr-django.git
   cd smarthr-django
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the Server**
   ```bash
   python manage.py runserver
   ```

7. **Visit the App**
   - Open browser → `http://127.0.0.1:8000`

---

## 👥 User Roles & Permissions

- **Admin**
  - Manage users
  - Approve/Reject leave requests
  - Set salary structure
  - Generate payroll
  - View reports
- **HR**
  - Approve/Reject leave requests
  - Manage attendance
  - Generate payroll
- **Employee**
  - Mark attendance
  - Apply for leave
  - View payroll history