# # from flask import Flask, request, jsonify
# # from flask_cors import CORS
# # from flask_mail import Mail, Message
# # from database import get_db_connection
# # from datetime import datetime
# # import hashlib
# # import random
# # import string

# # app = Flask(__name__)
# # CORS(app)

# # # ===== EMAIL CONFIGURATION =====
# # app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# # app.config['MAIL_PORT'] = 587
# # app.config['MAIL_USE_TLS'] = True
# # app.config['MAIL_USERNAME'] = 'tamalikhan2021@gmail.com'  
# # app.config['MAIL_PASSWORD'] = 'uwsz lwxg cdtf dwsn'     
# # app.config['MAIL_DEFAULT_SENDER'] = 'tamalikhan2021@gmail.com'

# # mail = Mail(app)

# # # Store OTPs temporarily
# # otp_storage = {}

# # def hash_password(password):
# #     return hashlib.sha256(password.encode()).hexdigest()

# # def generate_otp():
# #     return ''.join(random.choices(string.digits, k=6))

# # def send_otp_email(email, otp, user_type):
# #     try:
# #         msg = Message(
# #             subject=f'Your Login OTP - {user_type}',
# #             recipients=[email],
# #             body=f'''
# # Hello!

# # Your One-Time Password (OTP) for login is: {otp}

# # This OTP is valid for 5 minutes.

# # Do not share this OTP with anyone.

# # Thank you,
# # Student Complaint Management System
# #             '''
# #         )
# #         mail.send(msg)
# #         return True
# #     except Exception as e:
# #         print(f"Error sending email: {e}")
# #         return False

# # # ===== STUDENT ROUTES =====

# # @app.route('/api/register', methods=['POST'])
# # def register():
# #     try:
# #         data = request.json
# #         name = data.get('name')
# #         email = data.get('email')
# #         password = data.get('password')
        
# #         if not name or not email or not password:
# #             return jsonify({'error': 'All fields required'}), 400
        
# #         conn = get_db_connection()
# #         cursor = conn.cursor()
        
# #         cursor.execute('SELECT id FROM students WHERE email = %s', (email,))
# #         if cursor.fetchone():
# #             cursor.close()
# #             conn.close()
# #             return jsonify({'error': 'Email already registered'}), 400
        
# #         hashed_pw = hash_password(password)
# #         cursor.execute(
# #             'INSERT INTO students (name, email, password) VALUES (%s, %s, %s)',
# #             (name, email, hashed_pw)
# #         )
# #         conn.commit()
# #         student_id = cursor.lastrowid
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify({
# #             'message': 'Registration successful',
# #             'student_id': student_id
# #         }), 201
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/login/send-otp', methods=['POST'])
# # def send_login_otp():
# #     try:
# #         data = request.json
# #         email = data.get('email')
# #         password = data.get('password')
        
# #         if not email or not password:
# #             return jsonify({'error': 'Email and password required'}), 400
        
# #         conn = get_db_connection()
# #         cursor = conn.cursor(dictionary=True)
        
# #         hashed_pw = hash_password(password)
# #         cursor.execute(
# #             'SELECT id, name, email FROM students WHERE email = %s AND password = %s',
# #             (email, hashed_pw)
# #         )
# #         student = cursor.fetchone()
        
# #         cursor.close()
# #         conn.close()
        
# #         if not student:
# #             return jsonify({'error': 'Invalid credentials'}), 401
        
# #         otp = generate_otp()
# #         otp_storage[email] = {
# #             'otp': otp,
# #             'user_data': student,
# #             'user_type': 'student',
# #             'timestamp': datetime.now()
# #         }
        
# #         if send_otp_email(email, otp, 'Student'):
# #             return jsonify({
# #                 'message': 'OTP sent to your email',
# #                 'email': email
# #             }), 200
# #         else:
# #             return jsonify({'error': 'Failed to send OTP'}), 500
            
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/login/verify-otp', methods=['POST'])
# # def verify_login_otp():
# #     try:
# #         data = request.json
# #         email = data.get('email')
# #         otp = data.get('otp')
        
# #         if not email or not otp:
# #             return jsonify({'error': 'Email and OTP required'}), 400
        
# #         if email not in otp_storage:
# #             return jsonify({'error': 'OTP expired or not found'}), 400
        
# #         stored_data = otp_storage[email]
        
# #         if stored_data['otp'] != otp:
# #             return jsonify({'error': 'Invalid OTP'}), 401
        
# #         time_diff = (datetime.now() - stored_data['timestamp']).seconds
# #         if time_diff > 300:
# #             del otp_storage[email]
# #             return jsonify({'error': 'OTP expired'}), 400
        
# #         user_data = stored_data['user_data']
# #         del otp_storage[email]
        
# #         return jsonify({
# #             'message': 'Login successful',
# #             'user': user_data
# #         }), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # # ===== ADMIN ROUTES =====

# # @app.route('/api/admin/login/send-otp', methods=['POST'])
# # def send_admin_otp():
# #     try:
# #         data = request.json
# #         email = data.get('email')
# #         password = data.get('password')
        
# #         if email != 'khan.tamali2025@gmail.com' or password != 'admin123':
# #             return jsonify({'error': 'Invalid admin credentials'}), 401
        
# #         otp = generate_otp()
# #         otp_storage[email] = {
# #             'otp': otp,
# #             'user_data': {'email': email, 'role': 'admin'},
# #             'user_type': 'admin',
# #             'timestamp': datetime.now()
# #         }
        
# #         if send_otp_email(email, otp, 'Admin'):
# #             return jsonify({
# #                 'message': 'OTP sent to admin email',
# #                 'email': email
# #             }), 200
# #         else:
# #             return jsonify({'error': 'Failed to send OTP'}), 500
            
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/admin/login/verify-otp', methods=['POST'])
# # def verify_admin_otp():
# #     try:
# #         data = request.json
# #         email = data.get('email')
# #         otp = data.get('otp')
        
# #         if not email or not otp:
# #             return jsonify({'error': 'Email and OTP required'}), 400
        
# #         if email not in otp_storage:
# #             return jsonify({'error': 'OTP expired or not found'}), 400
        
# #         stored_data = otp_storage[email]
        
# #         if stored_data['otp'] != otp:
# #             return jsonify({'error': 'Invalid OTP'}), 401
        
# #         time_diff = (datetime.now() - stored_data['timestamp']).seconds
# #         if time_diff > 300:
# #             del otp_storage[email]
# #             return jsonify({'error': 'OTP expired'}), 400
        
# #         admin_data = stored_data['user_data']
# #         del otp_storage[email]
        
# #         return jsonify({
# #             'message': 'Admin login successful',
# #             'admin': admin_data
# #         }), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # # ===== COMPLAINT ROUTES =====

# # @app.route('/api/complaints', methods=['POST'])
# # def submit_complaint():
# #     try:
# #         data = request.json
# #         student_id = data.get('student_id')
# #         category = data.get('category')
# #         description = data.get('description')
        
# #         if not student_id or not category or not description:
# #             return jsonify({'error': 'All fields required'}), 400
        
# #         conn = get_db_connection()
# #         cursor = conn.cursor()
        
# #         cursor.execute(
# #             '''INSERT INTO complaints (student_id, category, description, status, created_at) 
# #                VALUES (%s, %s, %s, %s, %s)''',
# #             (student_id, category, description, 'Pending', datetime.now())
# #         )
# #         conn.commit()
# #         complaint_id = cursor.lastrowid
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify({
# #             'message': 'Complaint submitted successfully',
# #             'complaint_id': complaint_id
# #         }), 201
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/complaints/student/<int:student_id>', methods=['GET'])
# # def get_student_complaints(student_id):
# #     try:
# #         conn = get_db_connection()
# #         cursor = conn.cursor(dictionary=True)
        
# #         cursor.execute(
# #             '''SELECT c.*, s.name as student_name, s.email as student_email 
# #                FROM complaints c 
# #                JOIN students s ON c.student_id = s.id 
# #                WHERE c.student_id = %s 
# #                ORDER BY c.created_at DESC''',
# #             (student_id,)
# #         )
# #         complaints = cursor.fetchall()
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify(complaints), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/complaints', methods=['GET'])
# # def get_all_complaints():
# #     try:
# #         conn = get_db_connection()
# #         cursor = conn.cursor(dictionary=True)
        
# #         cursor.execute(
# #             '''SELECT c.*, s.name as student_name, s.email as student_email 
# #                FROM complaints c 
# #                JOIN students s ON c.student_id = s.id 
# #                ORDER BY c.created_at DESC'''
# #         )
# #         complaints = cursor.fetchall()
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify(complaints), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/complaints/<int:complaint_id>/status', methods=['PUT'])
# # def update_complaint_status(complaint_id):
# #     try:
# #         data = request.json
# #         status = data.get('status')
        
# #         if status not in ['Pending', 'In Progress', 'Resolved']:
# #             return jsonify({'error': 'Invalid status'}), 400
        
# #         conn = get_db_connection()
# #         cursor = conn.cursor()
        
# #         cursor.execute(
# #             'UPDATE complaints SET status = %s WHERE id = %s',
# #             (status, complaint_id)
# #         )
# #         conn.commit()
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify({'message': 'Status updated successfully'}), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/api/stats', methods=['GET'])
# # def get_stats():
# #     try:
# #         conn = get_db_connection()
# #         cursor = conn.cursor(dictionary=True)
        
# #         cursor.execute('SELECT COUNT(*) as total FROM complaints')
# #         total = cursor.fetchone()['total']
        
# #         cursor.execute("SELECT COUNT(*) as pending FROM complaints WHERE status = 'Pending'")
# #         pending = cursor.fetchone()['pending']
        
# #         cursor.execute("SELECT COUNT(*) as resolved FROM complaints WHERE status = 'Resolved'")
# #         resolved = cursor.fetchone()['resolved']
        
# #         cursor.close()
# #         conn.close()
        
# #         return jsonify({
# #             'total': total,
# #             'pending': pending,
# #             'resolved': resolved
# #         }), 200
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # if __name__ == '__main__':
# #     app.run(debug=True, port=5000)



# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from flask_mail import Mail, Message
# from database import get_db_connection
# from datetime import datetime
# import hashlib
# import random
# import string

# app = Flask(__name__)
# CORS(app)

# # ===== EMAIL CONFIGURATION =====
# app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USE_TLS'] = True
# app.config['MAIL_USERNAME'] = 'tamalikhan2021@gmail.com'  # Your Gmail
# app.config['MAIL_PASSWORD'] = 'uwsz lwxg cdtf dwsn'  # ← PUT YOUR GMAIL APP PASSWORD HERE!
# app.config['MAIL_DEFAULT_SENDER'] = 'tamalikhan2021@gmail.com'

# mail = Mail(app)

# # Store OTPs temporarily (in production use Redis)
# otp_storage = {}

# # Helper functions
# def hash_password(password):
#     return hashlib.sha256(password.encode()).hexdigest()

# def generate_otp():
#     return ''.join(random.choices(string.digits, k=6))

# def send_otp_email(email, otp, user_type, name="User"):
#     try:
#         msg = Message(
#             subject=f'Your Login OTP - {user_type}',
#             recipients=[email],
#             body=f'''
# Hello {name}!

# Your One-Time Password (OTP) for login is: {otp}

# This OTP is valid for 5 minutes.

# Do not share this OTP with anyone.

# Thank you,
# Student Complaint Management System
#             '''
#         )
#         mail.send(msg)
#         print(f"✅ OTP sent to {email}: {otp}")
#         return True
#     except Exception as e:
#         print(f"❌ Error sending email: {e}")
#         return False

# # ===== STUDENT ROUTES =====

# @app.route('/api/register', methods=['POST'])
# def register():
#     try:
#         data = request.json
#         name = data.get('name')
#         email = data.get('email')
#         password = data.get('password')
        
#         if not name or not email or not password:
#             return jsonify({'error': 'All fields required'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor()
        
#         cursor.execute('SELECT id FROM students WHERE email = %s', (email,))
#         if cursor.fetchone():
#             cursor.close()
#             conn.close()
#             return jsonify({'error': 'Email already registered'}), 400
        
#         hashed_pw = hash_password(password)
#         cursor.execute(
#             'INSERT INTO students (name, email, password) VALUES (%s, %s, %s)',
#             (name, email, hashed_pw)
#         )
#         conn.commit()
#         student_id = cursor.lastrowid
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({
#             'message': 'Registration successful',
#             'student_id': student_id
#         }), 201
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/login/send-otp', methods=['POST'])
# def send_login_otp():
#     try:
#         data = request.json
#         email = data.get('email', '').strip()
#         password = data.get('password', '').strip()
        
#         if not email or not password:
#             return jsonify({'error': 'Email and password required'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         hashed_pw = hash_password(password)
#         cursor.execute(
#             'SELECT id, name, email FROM students WHERE email = %s AND password = %s',
#             (email, hashed_pw)
#         )
#         student = cursor.fetchone()
        
#         cursor.close()
#         conn.close()
        
#         if not student:
#             return jsonify({'error': 'Invalid email or password'}), 401
        
#         # Generate and store OTP
#         otp = generate_otp()
#         otp_storage[email] = {
#             'otp': otp,
#             'user_data': student,
#             'user_type': 'student',
#             'timestamp': datetime.now()
#         }
        
#         # Send OTP via email
#         if send_otp_email(email, otp, 'Student', student['name']):
#             return jsonify({
#                 'message': 'OTP sent to your email',
#                 'email': email
#             }), 200
#         else:
#             return jsonify({'error': 'Failed to send OTP. Check email configuration.'}), 500
            
#     except Exception as e:
#         print(f"Error in send_login_otp: {e}")
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/login/verify-otp', methods=['POST'])
# def verify_login_otp():
#     try:
#         data = request.json
#         email = data.get('email', '').strip()
#         otp = data.get('otp', '').strip()
        
#         if not email or not otp:
#             return jsonify({'error': 'Email and OTP required'}), 400
        
#         if email not in otp_storage:
#             return jsonify({'error': 'OTP expired or not found. Please request new OTP.'}), 400
        
#         stored_data = otp_storage[email]
        
#         # Verify OTP
#         if stored_data['otp'] != otp:
#             return jsonify({'error': 'Invalid OTP. Please try again.'}), 401
        
#         # Check if OTP expired (5 minutes)
#         time_diff = (datetime.now() - stored_data['timestamp']).seconds
#         if time_diff > 300:
#             del otp_storage[email]
#             return jsonify({'error': 'OTP expired. Please request new OTP.'}), 400
        
#         # OTP valid - return user data
#         user_data = stored_data['user_data']
#         del otp_storage[email]  # Remove used OTP
        
#         return jsonify({
#             'message': 'Login successful',
#             'user': user_data
#         }), 200
        
#     except Exception as e:
#         print(f"Error in verify_login_otp: {e}")
#         return jsonify({'error': str(e)}), 500

# # ===== ADMIN ROUTES (NOW USING DATABASE) =====

# @app.route('/api/admin/login/send-otp', methods=['POST'])
# def send_admin_otp():
#     try:
#         data = request.json
#         email = data.get('email', '').strip()
#         password = data.get('password', '').strip()
        
#         print(f"Admin Login Attempt:")
#         print(f"  Email: '{email}'")
#         print(f"  Password: '{password}'")
        
#         if not email or not password:
#             return jsonify({'error': 'Email and password required'}), 400
        
#         # Check admin credentials from DATABASE
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         hashed_pw = hash_password(password)
#         cursor.execute(
#             'SELECT id, name, email FROM admins WHERE email = %s AND password = %s',
#             (email, hashed_pw)
#         )
#         admin = cursor.fetchone()
        
#         cursor.close()
#         conn.close()
        
#         if not admin:
#             print(f"  ❌ Invalid admin credentials!")
#             return jsonify({'error': 'Invalid admin email or password'}), 401
        
#         print(f"  ✅ Admin verified: {admin['name']}")
        
#         # Generate OTP
#         otp = generate_otp()
#         otp_storage[email] = {
#             'otp': otp,
#             'user_data': admin,
#             'user_type': 'admin',
#             'timestamp': datetime.now()
#         }
        
#         print(f"  OTP Generated: {otp}")
        
#         # Send OTP to admin's email
#         if send_otp_email(email, otp, 'Admin', admin['name']):
#             return jsonify({
#                 'message': 'OTP sent to admin email',
#                 'email': email
#             }), 200
#         else:
#             return jsonify({'error': 'Failed to send OTP. Check email configuration.'}), 500
            
#     except Exception as e:
#         print(f"Error in send_admin_otp: {e}")
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/admin/login/verify-otp', methods=['POST'])
# def verify_admin_otp():
#     try:
#         data = request.json
#         email = data.get('email', '').strip()
#         otp = data.get('otp', '').strip()
        
#         if not email or not otp:
#             return jsonify({'error': 'Email and OTP required'}), 400
        
#         if email not in otp_storage:
#             return jsonify({'error': 'OTP expired or not found'}), 400
        
#         stored_data = otp_storage[email]
        
#         # Verify OTP
#         if stored_data['otp'] != otp:
#             return jsonify({'error': 'Invalid OTP'}), 401
        
#         # Check expiry
#         time_diff = (datetime.now() - stored_data['timestamp']).seconds
#         if time_diff > 300:
#             del otp_storage[email]
#             return jsonify({'error': 'OTP expired'}), 400
        
#         # Valid OTP
#         admin_data = stored_data['user_data']
#         del otp_storage[email]
        
#         return jsonify({
#             'message': 'Admin login successful',
#             'admin': admin_data
#         }), 200
        
#     except Exception as e:
#         print(f"Error in verify_admin_otp: {e}")
#         return jsonify({'error': str(e)}), 500

# # ===== COMPLAINT ROUTES =====

# @app.route('/api/complaints', methods=['POST'])
# def submit_complaint():
#     try:
#         data = request.json
#         student_id = data.get('student_id')
#         category = data.get('category')
#         description = data.get('description')
        
#         if not student_id or not category or not description:
#             return jsonify({'error': 'All fields required'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor()
        
#         cursor.execute(
#             '''INSERT INTO complaints (student_id, category, description, status, created_at) 
#                VALUES (%s, %s, %s, %s, %s)''',
#             (student_id, category, description, 'Pending', datetime.now())
#         )
#         conn.commit()
#         complaint_id = cursor.lastrowid
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({
#             'message': 'Complaint submitted successfully',
#             'complaint_id': complaint_id
#         }), 201
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/complaints/student/<int:student_id>', methods=['GET'])
# def get_student_complaints(student_id):
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         cursor.execute(
#             '''SELECT c.*, s.name as student_name, s.email as student_email 
#                FROM complaints c 
#                JOIN students s ON c.student_id = s.id 
#                WHERE c.student_id = %s 
#                ORDER BY c.created_at DESC''',
#             (student_id,)
#         )
#         complaints = cursor.fetchall()
        
#         # Get comments for each complaint
#         for complaint in complaints:
#             cursor.execute(
#                 '''SELECT * FROM comments 
#                    WHERE complaint_id = %s 
#                    ORDER BY created_at DESC''',
#                 (complaint['id'],)
#             )
#             complaint['comments'] = cursor.fetchall()
        
#         cursor.close()
#         conn.close()
        
#         return jsonify(complaints), 200
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/complaints', methods=['GET'])
# def get_all_complaints():
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         cursor.execute(
#             '''SELECT c.*, s.name as student_name, s.email as student_email 
#                FROM complaints c 
#                JOIN students s ON c.student_id = s.id 
#                ORDER BY c.created_at DESC'''
#         )
#         complaints = cursor.fetchall()
        
#         # Get comments for each complaint
#         for complaint in complaints:
#             cursor.execute(
#                 '''SELECT * FROM comments 
#                    WHERE complaint_id = %s 
#                    ORDER BY created_at DESC''',
#                 (complaint['id'],)
#             )
#             complaint['comments'] = cursor.fetchall()
        
#         cursor.close()
#         conn.close()
        
#         return jsonify(complaints), 200
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/complaints/<int:complaint_id>/status', methods=['PUT'])
# def update_complaint_status(complaint_id):
#     try:
#         data = request.json
#         status = data.get('status')
        
#         if status not in ['Pending', 'In Progress', 'Resolved']:
#             return jsonify({'error': 'Invalid status'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor()
        
#         cursor.execute(
#             'UPDATE complaints SET status = %s, updated_at = %s WHERE id = %s',
#             (status, datetime.now(), complaint_id)
#         )
#         conn.commit()
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({'message': 'Status updated successfully'}), 200
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ===== COMMENT/FEEDBACK ROUTES =====

# @app.route('/api/complaints/<int:complaint_id>/comments', methods=['POST'])
# def add_comment():
#     try:
#         data = request.json
#         complaint_id = data.get('complaint_id')
#         comment_text = data.get('comment')
#         admin_id = data.get('admin_id')
#         admin_name = data.get('admin_name')
#         admin_email = data.get('admin_email')
        
#         if not comment_text or not admin_id:
#             return jsonify({'error': 'Comment text and admin info required'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor()
        
#         cursor.execute(
#             '''INSERT INTO comments (complaint_id, admin_id, admin_name, admin_email, comment_text, created_at) 
#                VALUES (%s, %s, %s, %s, %s, %s)''',
#             (complaint_id, admin_id, admin_name, admin_email, comment_text, datetime.now())
#         )
#         conn.commit()
#         comment_id = cursor.lastrowid
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({
#             'message': 'Comment added successfully',
#             'comment_id': comment_id
#         }), 201
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/complaints/<int:complaint_id>/comments', methods=['GET'])
# def get_comments(complaint_id):
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         cursor.execute(
#             '''SELECT * FROM comments 
#                WHERE complaint_id = %s 
#                ORDER BY created_at DESC''',
#             (complaint_id,)
#         )
#         comments = cursor.fetchall()
        
#         cursor.close()
#         conn.close()
        
#         return jsonify(comments), 200
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/stats', methods=['GET'])
# def get_stats():
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
        
#         cursor.execute('SELECT COUNT(*) as total FROM complaints')
#         total = cursor.fetchone()['total']
        
#         cursor.execute("SELECT COUNT(*) as pending FROM complaints WHERE status = 'Pending'")
#         pending = cursor.fetchone()['pending']
        
#         cursor.execute("SELECT COUNT(*) as in_progress FROM complaints WHERE status = 'In Progress'")
#         in_progress = cursor.fetchone()['in_progress']
        
#         cursor.execute("SELECT COUNT(*) as resolved FROM complaints WHERE status = 'Resolved'")
#         resolved = cursor.fetchone()['resolved']
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({
#             'total': total,
#             'pending': pending,
#             'in_progress': in_progress,
#             'resolved': resolved
#         }), 200
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ===== ADMIN MANAGEMENT ROUTES (Optional - for adding more admins) =====

# @app.route('/api/admin/register', methods=['POST'])
# def register_admin():
#     try:
#         data = request.json
#         name = data.get('name')
#         email = data.get('email')
#         password = data.get('password')
        
#         if not name or not email or not password:
#             return jsonify({'error': 'All fields required'}), 400
        
#         conn = get_db_connection()
#         cursor = conn.cursor()
        
#         cursor.execute('SELECT id FROM admins WHERE email = %s', (email,))
#         if cursor.fetchone():
#             cursor.close()
#             conn.close()
#             return jsonify({'error': 'Admin email already exists'}), 400
        
#         hashed_pw = hash_password(password)
#         cursor.execute(
#             'INSERT INTO admins (name, email, password) VALUES (%s, %s, %s)',
#             (name, email, hashed_pw)
#         )
#         conn.commit()
#         admin_id = cursor.lastrowid
        
#         cursor.close()
#         conn.close()
        
#         return jsonify({
#             'message': 'Admin registered successfully',
#             'admin_id': admin_id
#         }), 201
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# if __name__ == '__main__':
#     print("=" * 60)
#     print("🚀 Starting Flask Server...")
#     print("=" * 60)
#     print("✅ Admin credentials are now stored in DATABASE")
#     print("✅ Default Admin:")
#     print("   Email: khan.tamali2025@gmail.com")
#     print("   Password: admin123")
#     print("=" * 60)
#     app.run(debug=True, port=5000)


from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_mail import Mail, Message
from database import get_db_connection
from datetime import datetime
import hashlib
import random
import string

app = Flask(__name__)
CORS(app)

# ===== EMAIL CONFIGURATION =====
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'tamalikhan2021@gmail.com'  # Your Gmail
app.config['MAIL_PASSWORD'] = 'uwsz lwxg cdtf dwsn'  # ← PUT YOUR GMAIL APP PASSWORD HERE!
app.config['MAIL_DEFAULT_SENDER'] = 'tamalikhan2021@gmail.com'

mail = Mail(app)

# Store OTPs temporarily (in production use Redis)
otp_storage = {}

# Helper functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_otp():
    return ''.join(random.choices(string.digits, k=6))

def send_otp_email(email, otp, user_type, name="User"):
    try:
        msg = Message(
            subject=f'Your Login OTP - {user_type}',
            recipients=[email],
            body=f'''
Hello {name}!

Your One-Time Password (OTP) for login is: {otp}

This OTP is valid for 5 minutes.

Do not share this OTP with anyone.

Thank you,
Student Complaint Management System
            '''
        )
        mail.send(msg)
        print(f"✅ OTP sent to {email}: {otp}")
        return True
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        return False

# ===== STUDENT ROUTES =====

@app.route('/api/register', methods=['POST'])
def register():
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        
        if not name or not email or not password:
            return jsonify({'error': 'All fields required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id FROM students WHERE email = %s', (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'Email already registered'}), 400
        
        hashed_pw = hash_password(password)
        cursor.execute(
            'INSERT INTO students (name, email, password) VALUES (%s, %s, %s)',
            (name, email, hashed_pw)
        )
        conn.commit()
        student_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Registration successful',
            'student_id': student_id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/login/send-otp', methods=['POST'])
def send_login_otp():
    try:
        data = request.json
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        hashed_pw = hash_password(password)
        cursor.execute(
            'SELECT id, name, email FROM students WHERE email = %s AND password = %s',
            (email, hashed_pw)
        )
        student = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if not student:
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Generate and store OTP
        otp = generate_otp()
        otp_storage[email] = {
            'otp': otp,
            'user_data': student,
            'user_type': 'student',
            'timestamp': datetime.now()
        }
        
        # Send OTP via email
        if send_otp_email(email, otp, 'Student', student['name']):
            return jsonify({
                'message': 'OTP sent to your email',
                'email': email
            }), 200
        else:
            return jsonify({'error': 'Failed to send OTP. Check email configuration.'}), 500
            
    except Exception as e:
        print(f"Error in send_login_otp: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/login/verify-otp', methods=['POST'])
def verify_login_otp():
    try:
        data = request.json
        email = data.get('email', '').strip()
        otp = data.get('otp', '').strip()
        
        if not email or not otp:
            return jsonify({'error': 'Email and OTP required'}), 400
        
        if email not in otp_storage:
            return jsonify({'error': 'OTP expired or not found. Please request new OTP.'}), 400
        
        stored_data = otp_storage[email]
        
        # Verify OTP
        if stored_data['otp'] != otp:
            return jsonify({'error': 'Invalid OTP. Please try again.'}), 401
        
        # Check if OTP expired (5 minutes)
        time_diff = (datetime.now() - stored_data['timestamp']).seconds
        if time_diff > 300:
            del otp_storage[email]
            return jsonify({'error': 'OTP expired. Please request new OTP.'}), 400
        
        # OTP valid - return user data
        user_data = stored_data['user_data']
        del otp_storage[email]  # Remove used OTP
        
        return jsonify({
            'message': 'Login successful',
            'user': user_data
        }), 200
        
    except Exception as e:
        print(f"Error in verify_login_otp: {e}")
        return jsonify({'error': str(e)}), 500

# ===== ADMIN ROUTES (NOW USING DATABASE) =====

@app.route('/api/admin/login/send-otp', methods=['POST'])
def send_admin_otp():
    try:
        data = request.json
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        print(f"Admin Login Attempt:")
        print(f"  Email: '{email}'")
        print(f"  Password: '{password}'")
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        # Check admin credentials from DATABASE
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        hashed_pw = hash_password(password)
        cursor.execute(
            'SELECT id, name, email FROM admins WHERE email = %s AND password = %s',
            (email, hashed_pw)
        )
        admin = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if not admin:
            print(f"  ❌ Invalid admin credentials!")
            return jsonify({'error': 'Invalid admin email or password'}), 401
        
        print(f"  ✅ Admin verified: {admin['name']}")
        
        # Generate OTP
        otp = generate_otp()
        otp_storage[email] = {
            'otp': otp,
            'user_data': admin,
            'user_type': 'admin',
            'timestamp': datetime.now()
        }
        
        print(f"  OTP Generated: {otp}")
        
        # Send OTP to admin's email
        if send_otp_email(email, otp, 'Admin', admin['name']):
            return jsonify({
                'message': 'OTP sent to admin email',
                'email': email
            }), 200
        else:
            return jsonify({'error': 'Failed to send OTP. Check email configuration.'}), 500
            
    except Exception as e:
        print(f"Error in send_admin_otp: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/login/verify-otp', methods=['POST'])
def verify_admin_otp():
    try:
        data = request.json
        email = data.get('email', '').strip()
        otp = data.get('otp', '').strip()
        
        if not email or not otp:
            return jsonify({'error': 'Email and OTP required'}), 400
        
        if email not in otp_storage:
            return jsonify({'error': 'OTP expired or not found'}), 400
        
        stored_data = otp_storage[email]
        
        # Verify OTP
        if stored_data['otp'] != otp:
            return jsonify({'error': 'Invalid OTP'}), 401
        
        # Check expiry
        time_diff = (datetime.now() - stored_data['timestamp']).seconds
        if time_diff > 300:
            del otp_storage[email]
            return jsonify({'error': 'OTP expired'}), 400
        
        # Valid OTP
        admin_data = stored_data['user_data']
        del otp_storage[email]
        
        return jsonify({
            'message': 'Admin login successful',
            'admin': admin_data
        }), 200
        
    except Exception as e:
        print(f"Error in verify_admin_otp: {e}")
        return jsonify({'error': str(e)}), 500

# ===== COMPLAINT ROUTES =====

@app.route('/api/complaints', methods=['POST'])
def submit_complaint():
    try:
        data = request.json
        student_id = data.get('student_id')
        category = data.get('category')
        description = data.get('description')
        
        if not student_id or not category or not description:
            return jsonify({'error': 'All fields required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            '''INSERT INTO complaints (student_id, category, description, status, created_at) 
               VALUES (%s, %s, %s, %s, %s)''',
            (student_id, category, description, 'Pending', datetime.now())
        )
        conn.commit()
        complaint_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Complaint submitted successfully',
            'complaint_id': complaint_id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/complaints/student/<int:student_id>', methods=['GET'])
def get_student_complaints(student_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            '''SELECT c.*, s.name as student_name, s.email as student_email 
               FROM complaints c 
               JOIN students s ON c.student_id = s.id 
               WHERE c.student_id = %s 
               ORDER BY c.created_at DESC''',
            (student_id,)
        )
        complaints = cursor.fetchall()
        
        # Get comments for each complaint
        for complaint in complaints:
            cursor.execute(
                '''SELECT * FROM comments 
                   WHERE complaint_id = %s 
                   ORDER BY created_at DESC''',
                (complaint['id'],)
            )
            complaint['comments'] = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify(complaints), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/complaints', methods=['GET'])
def get_all_complaints():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            '''SELECT c.*, s.name as student_name, s.email as student_email 
               FROM complaints c 
               JOIN students s ON c.student_id = s.id 
               ORDER BY c.created_at DESC'''
        )
        complaints = cursor.fetchall()
        
        # Get comments for each complaint
        for complaint in complaints:
            cursor.execute(
                '''SELECT * FROM comments 
                   WHERE complaint_id = %s 
                   ORDER BY created_at DESC''',
                (complaint['id'],)
            )
            complaint['comments'] = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify(complaints), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/complaints/<int:complaint_id>/status', methods=['PUT'])
def update_complaint_status(complaint_id):
    try:
        data = request.json
        status = data.get('status')
        
        if status not in ['Pending', 'In Progress', 'Resolved']:
            return jsonify({'error': 'Invalid status'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'UPDATE complaints SET status = %s, updated_at = %s WHERE id = %s',
            (status, datetime.now(), complaint_id)
        )
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return jsonify({'message': 'Status updated successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== COMMENT/FEEDBACK ROUTES =====

@app.route('/api/complaints/<int:complaint_id>/comments', methods=['POST'])
def add_comment(complaint_id):
    try:
        data = request.json
        comment_text = data.get('comment')
        admin_id = data.get('admin_id')
        admin_name = data.get('admin_name')
        admin_email = data.get('admin_email')
        
        if not comment_text or not admin_id:
            return jsonify({'error': 'Comment text and admin info required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            '''INSERT INTO comments (complaint_id, admin_id, admin_name, admin_email, comment_text, created_at) 
               VALUES (%s, %s, %s, %s, %s, %s)''',
            (complaint_id, admin_id, admin_name, admin_email, comment_text, datetime.now())
        )
        conn.commit()
        comment_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Comment added successfully',
            'comment_id': comment_id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/complaints/<int:complaint_id>/comments', methods=['GET'])
def get_comments(complaint_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            '''SELECT * FROM comments 
               WHERE complaint_id = %s 
               ORDER BY created_at DESC''',
            (complaint_id,)
        )
        comments = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify(comments), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute('SELECT COUNT(*) as total FROM complaints')
        total = cursor.fetchone()['total']
        
        cursor.execute("SELECT COUNT(*) as pending FROM complaints WHERE status = 'Pending'")
        pending = cursor.fetchone()['pending']
        
        cursor.execute("SELECT COUNT(*) as in_progress FROM complaints WHERE status = 'In Progress'")
        in_progress = cursor.fetchone()['in_progress']
        
        cursor.execute("SELECT COUNT(*) as resolved FROM complaints WHERE status = 'Resolved'")
        resolved = cursor.fetchone()['resolved']
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'total': total,
            'pending': pending,
            'in_progress': in_progress,
            'resolved': resolved
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== ADMIN MANAGEMENT ROUTES (Optional - for adding more admins) =====

@app.route('/api/admin/register', methods=['POST'])
def register_admin():
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        
        if not name or not email or not password:
            return jsonify({'error': 'All fields required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id FROM admins WHERE email = %s', (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'Admin email already exists'}), 400
        
        hashed_pw = hash_password(password)
        cursor.execute(
            'INSERT INTO admins (name, email, password) VALUES (%s, %s, %s)',
            (name, email, hashed_pw)
        )
        conn.commit()
        admin_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Admin registered successfully',
            'admin_id': admin_id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Starting Flask Server...")
    print("=" * 60)
    print("✅ Admin credentials are now stored in DATABASE")
    print("✅ Default Admin:")
    print("   Email: khan.tamali2025@gmail.com")
    print("   Password: admin123")
    print("=" * 60)
    app.run(debug=True, port=5000)