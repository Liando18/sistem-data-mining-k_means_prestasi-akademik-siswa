from app.database import db

class Klaster(db.Model):
    __tablename__ = 'klaster'
    
    id_klaster = db.Column(db.Integer, primary_key=True)
    klaster = db.Column(db.Integer, unique=True, nullable=False)
    keterangan = db.Column(db.String(20), nullable=True)
    
    def __repr__(self):
        return f'<Klaster {self.nama_klaster}>'
    
    def to_dict(self):
        return {
            'id_klaster': self.id_klaster,
            'nama_klaster': self.nama_klaster,
            'keterangan': self.keterangan,
        }