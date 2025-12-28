from flask import render_template
from app.database import db
from app.models import User, Siswa, Kelas, Hasil, Klaster

class DashboardController:
    @staticmethod
    def index():
        total_user = User.query.count()
        total_siswa = Siswa.query.count()
        total_kelas = Kelas.query.count()

        hasil_klaster = (
            db.session.query(
                Klaster.klaster,
                db.func.count(Hasil.id_hasil)
            )
            .join(Hasil, Hasil.id_klaster == Klaster.id_klaster)
            .group_by(Klaster.klaster)
            .all()
        )

        labels = [f"Klaster {h[0]}" for h in hasil_klaster]
        data = [h[1] for h in hasil_klaster]

        return render_template(
            'dashboard/dashboard.html',
            total_user=total_user,
            total_siswa=total_siswa,
            total_kelas=total_kelas,
            chart_labels=labels,
            chart_data=data
        )
