from flask import render_template, request, redirect, url_for, flash
from app.models import Kelas, User
from app.database import db

class DataKelasController:
    @staticmethod
    def index():
        kelas_list = Kelas.query.all()
        gurus = User.query.filter_by(role=3).all()
        return render_template('dashboard/data-kelas.html', kelas_list=kelas_list, gurus=gurus)
    
    @staticmethod
    def create():
        if request.method == 'POST':
            try:
                kelas_name = request.form.get('kelas')
                id_user = request.form.get('id_user')
                
                existing = Kelas.query.filter_by(kelas=kelas_name).first()
                if existing:
                    flash('Nama kelas sudah terdaftar', 'danger')
                    return redirect(url_for('dashboard.data_kelas'))
                
                new_kelas = Kelas(
                    kelas=kelas_name,
                    id_user=int(id_user)
                )
                
                db.session.add(new_kelas)
                db.session.commit()
                
                flash('Data kelas berhasil ditambahkan', 'success')
                return redirect(url_for('dashboard.data_kelas'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_kelas'))
        
        return redirect(url_for('dashboard.data_kelas'))
    
    @staticmethod
    def update(id):
        kelas = Kelas.query.get_or_404(id)
        
        if request.method == 'POST':
            try:
                kelas.kelas = request.form.get('kelas')
                kelas.id_user = int(request.form.get('id_user'))
                
                db.session.commit()
                
                flash('Data kelas berhasil diupdate', 'success')
                return redirect(url_for('dashboard.data_kelas'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_kelas'))
        
        gurus = User.query.filter_by(role=3).all()
        kelas_list = Kelas.query.all()
        return render_template('dashboard/data-kelas.html', edit_kelas=kelas, kelas_list=kelas_list, gurus=gurus)
    
    @staticmethod
    def delete(id):
        kelas = Kelas.query.get_or_404(id)
        try:
            db.session.delete(kelas)
            db.session.commit()
            flash('Data kelas berhasil dihapus', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
        
        return redirect(url_for('dashboard.data_kelas'))