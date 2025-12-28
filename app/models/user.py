from app.database import db
from datetime import datetime

ROLES = {
    'operator': 1,
    'kepala': 2,
    'guru': 3
}

ROLE_NAMES = {
    1: 'Operator',
    2: 'Kepala',
    3: 'Guru'
}

class User(db.Model):
    __tablename__ = 'user'
    
    id_user = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password = db.Column(db.String(15), nullable=False)
    nama_user = db.Column(db.String(25), nullable=False)
    role = db.Column(db.Integer, nullable=False, default=2)
    
    def __repr__(self):
        return f'<User {self.username}>'
    
    def get_role_name(self):
        return ROLE_NAMES.get(int(self.role), 'Unknown')
    
    def is_operator(self):
        return int(self.role) == ROLES['operator']
    
    def is_kepala(self):
        return int(self.role) == ROLES['kepala']
    
    def is_guru(self):
        return int(self.role) == ROLES['guru']
    
    def to_dict(self):
        return {
            'id_user': self.id_user,
            'username': self.username,
            'password': self.password,
            'nama_user': self.nama_user,
            'role': int(self.role),
            'role_name': self.get_role_name(),
        }