from app.database import db

class Siswa(db.Model):
    __tablename__ = 'siswa'
    
    id_siswa = db.Column(db.Integer, primary_key=True)
    nisn = db.Column(db.String(15), unique=True, nullable=False)
    nama_siswa = db.Column(db.String(30), nullable=False)
    id_kelas = db.Column(
        db.Integer,
        db.ForeignKey("kelas.id_kelas", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False
    )
    
    kelas = db.relationship(
        "Kelas",
        backref=db.backref("siswa_list", cascade="all, delete-orphan", passive_deletes=True)
    )
    
    def __repr__(self):
        return f'<Siswa {self.nama_siswa}>'
    
    def get_full_info(self):
        return f"{self.nama_siswa} ({self.nisn}) - Kelas {self.kelas.kelas}"
    
    def to_dict(self):
        return {
            'id_siswa': self.id_siswa,
            'nisn': self.nisn,
            'nama_siswa': self.nama_siswa,
            'id_kelas': self.id_kelas,
            'kelas': self.kelas.kelas if self.kelas else None
        }