from app.database import db

class Kelas(db.Model):
    __tablename__ = 'kelas'
    
    id_kelas = db.Column(db.Integer, primary_key=True)
    kelas = db.Column(db.String(10), unique=True, nullable=False)
    id_user = db.Column(
        db.Integer,
        db.ForeignKey("user.id_user", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False
    )
    
    user = db.relationship(
        "User",
        backref=db.backref("kelas_list", cascade="all, delete-orphan", passive_deletes=True)
    )
    
    def __repr__(self):
        return f'<Kelas {self.kelas}>'
    
    def get_full_info(self):
        return f"Kelas {self.kelas} - {self.user.nama_user}"
    
    def to_dict(self):
        return {
            'id_kelas': self.id_kelas,
            'kelas': self.kelas,
            'id_user': self.id_user,
            'nama_guru': self.user.nama_user if self.user else '-',
        }