# 🎓 Student Complaint Management System

A complete web application for managing student complaints with beautiful gradient UI.

---

## 📋 FEATURES

✅ Student Registration & Login
✅ Submit Complaints with Categories
✅ Track Complaint Status
✅ Admin Dashboard
✅ Real-time Status Updates
✅ Beautiful Gradient UI Design
✅ MySQL Database Integration
✅ RESTful API with Flask

---

## 🛠️ TECHNOLOGY STACK

**Frontend:**
- HTML5, CSS3 (Tailwind CSS)
- Vanilla JavaScript

**Backend:**
- Python 3.x
- Flask (Web Framework)
- Flask-CORS

**Database:**
- MySQL 8.0+

---

## 📦 INSTALLATION GUIDE

### Step 1: Install Prerequisites

#### Install Python (if not installed)
- Download from: https://www.python.org/downloads/
- Version: Python 3.8 or higher
- ✅ Check: `python --version`

#### Install MySQL (if not installed)
- Download from: https://dev.mysql.com/downloads/
- Version: MySQL 8.0 or higher
- ✅ Check: `mysql --version`

---

### Step 2: Setup Database

1. **Start MySQL Server**
```bash
   # Windows: Start from Services
   # Mac: brew services start mysql
   # Linux: sudo systemctl start mysql
```

2. **Login to MySQL**
```bash
   mysql -u root -p
```

3. **Create Database & Tables**
```bash
   # Copy all content from database/schema.sql
   # Paste in MySQL terminal
   # Or use this command:
   mysql -u root -p < database/schema.sql
```

4. **Verify Tables Created**
```sql
   USE complaint_db;
   SHOW TABLES;
   -- Should show: students, complaints, admins
```

---

### Step 3: Setup Backend

1. **Navigate to backend folder**
```bash
   cd backend
```

2. **Create Virtual Environment (Recommended)**
```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
```

3. **Install Dependencies**
```bash
   pip install -r requirements.txt
```

4. **Configure Database Connection**
   - Open `backend/database.py`
   - Update these lines:
```python
   host='localhost',        # Your MySQL host
   database='complaint_db', # Database name
   user='root',            # Your MySQL username
   password='Tamali@2005' # ⚠️ CHANGE THIS!
```

5. **Test Database Connection**
```bash
   python database.py
```
   - Should show: ✅ Database connection successful!

6. **Start Flask Server**
```bash
   python app.py
```
   - Server will start at: http://localhost:5000
   - You should see: `* Running on http://127.0.0.1:5000`

---

### Step 4: Setup Frontend

#### Option A: Simple HTML Version (No installation needed)

1. Open `frontend/index.html` in any browser
2. ✅ Done! Application is ready to use

#### Option B: Connect to Backend (For production)

1. **Update API URL in index.html**
   - Open `frontend/index.html`
   - Find line: `const API_URL = 'http://localhost:5000/api';`
   - This is already correct for local development

2. **Open in Browser**
   - Double-click `index.html`
   - Or use Live Server in VS Code

---

## 🚀 USAGE GUIDE

### For Students:

1. **Register**
   - Click "Student Registration"
   - Enter Name, Email, Password
   - Click "Register"

2. **Login**
   - Click "Student Login"
   - Enter Email & Password
   - Click "Login"

3. **Submit Complaint**
   - Select Category from dropdown
   - Write Description
   - Click "Submit Complaint"

4. **View Complaints**
   - See all your complaints
   - Check status (Pending/In Progress/Resolved)

### For Admin:

1. **Login**
   - Click "Admin Login"
   - Email: `admin@college.com`
   - Password: `admin123`

2. **View Dashboard**
   - See total complaints statistics
   - View all student complaints

3. **Manage Complaints**
   - Change status using dropdown
   - Update from Pending → In Progress → Resolved

---

## 🎨 PROJECT STRUCTURE