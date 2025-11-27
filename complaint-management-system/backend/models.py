"""
Database Models - Object-Oriented representation of database tables
"""

class Student:
    def __init__(self, id=None, name=None, email=None, password=None, created_at=None):
        self.id = id
        self.name = name
        self.email = email
        self.password = password
        self.created_at = created_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'created_at': str(self.created_at) if self.created_at else None
        }

class Complaint:
    def __init__(self, id=None, student_id=None, category=None, 
                 description=None, status='Pending', created_at=None, updated_at=None):
        self.id = id
        self.student_id = student_id
        self.category = category
        self.description = description
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'category': self.category,
            'description': self.description,
            'status': self.status,
            'created_at': str(self.created_at) if self.created_at else None,
            'updated_at': str(self.updated_at) if self.updated_at else None
        }

class Admin:
    def __init__(self, id=None, email=None, password=None, created_at=None):
        self.id = id
        self.email = email
        self.password = password
        self.created_at = created_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'created_at': str(self.created_at) if self.created_at else None
        }