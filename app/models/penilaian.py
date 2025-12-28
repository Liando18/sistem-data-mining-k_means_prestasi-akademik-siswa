from app import db

class Penilaian(db.Model):
    __tablename__ = 'penilaian'
    
    id_penilaian = db.Column(db.Integer, primary_key=True)
    rrgp = db.Column(db.Float, nullable=False)
    rsp = db.Column(db.Integer, nullable=False)
    rrgl = db.Column(db.Float, nullable=False)
    rsl = db.Column(db.Integer, nullable=False)
    jp = db.Column(db.Integer, nullable=False)

    id_siswa = db.Column(
        db.Integer,
        db.ForeignKey("siswa.id_siswa", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False
    )
    
    siswa = db.relationship(
        "Siswa",
        backref=db.backref("penilaian", cascade="all, delete-orphan", passive_deletes=True)
    )
    
    def __repr__(self):
        return f'<Penilaian Siswa ID: {self.id_siswa}>'
    
    def to_dict(self):
        return {
            'id_penilaian': self.id_penilaian,
            'rrgp': self.rrgp,
            'rsp': self.rsp,
            'rrgl': self.rrgl,
            'rsl': self.rsl,
            'jp': self.jp,
            'id_siswa': self.id_siswa,
        }