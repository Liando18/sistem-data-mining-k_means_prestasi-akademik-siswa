from app import db

class Hasil(db.Model):
    __tablename__ = 'hasil'
    
    id_hasil = db.Column(db.Integer, primary_key=True)
    
    id_penilaian = db.Column(
        db.Integer, 
        db.ForeignKey("penilaian.id_penilaian", onupdate="CASCADE", ondelete="CASCADE"), 
        nullable=False
    )

    id_klaster = db.Column(
        db.Integer, 
        db.ForeignKey("klaster.id_klaster", onupdate="CASCADE", ondelete="CASCADE"), 
        nullable=False
    )
    
    penilaian = db.relationship(
        "Penilaian", 
        backref=db.backref("hasil", cascade="all, delete", passive_deletes=True)
    )
    
    klaster = db.relationship(
        "Klaster", 
        backref=db.backref("hasil", cascade="all, delete", passive_deletes=True)
    )

    def __repr__(self):
        return f'<Hasil Penilaian ID: {self.id_penilaian} - Klaster ID: {self.id_klaster}>'
    
    def to_dict(self):
        return {
            'id_hasil': self.id_hasil,
            'id_penilaian': self.id_penilaian,
            'id_klaster': self.id_klaster,
        }
