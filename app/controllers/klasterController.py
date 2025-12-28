from flask import render_template, request, redirect, url_for, flash
from app.models import Klaster
from app.database import db

class DataKlasterController:
    @staticmethod
    def index():
        klasters = Klaster.query.all()
        return render_template('dashboard/klaster.html', klasters=klasters)
    
    @staticmethod
    def create():
        if request.method == 'POST':
            try:
                klaster = request.form.get('klaster')
                keterangan = request.form.get('keterangan')
                
                existing = Klaster.query.filter_by(klaster=klaster).first()
                if existing:
                    flash('Klaster sudah terdaftar', 'danger')
                    return redirect(url_for('dashboard.data_klaster'))
                
                new_klaster = Klaster(
                    klaster=int(klaster),
                    keterangan=keterangan
                )
                
                db.session.add(new_klaster)
                db.session.commit()
                
                flash('Data klaster berhasil ditambahkan', 'success')
                return redirect(url_for('dashboard.data_klaster'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_klaster'))
        
        return redirect(url_for('dashboard.data_klaster'))
    
    @staticmethod
    def update(id):
        klaster = Klaster.query.get_or_404(id)
        
        if request.method == 'POST':
            try:
                klaster.klaster = int(request.form.get('klaster'))
                klaster.keterangan = request.form.get('keterangan')
                
                db.session.commit()
                
                flash('Data klaster berhasil diupdate', 'success')
                return redirect(url_for('dashboard.data_klaster'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_klaster'))
        
        klasters = Klaster.query.all()
        return render_template('dashboard/klaster.html', edit_klaster=klaster, klasters=klasters)
    
    @staticmethod
    def delete(id):
        klaster = Klaster.query.get_or_404(id)
        try:
            db.session.delete(klaster)
            db.session.commit()
            flash('Data klaster berhasil dihapus', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
        
        return redirect(url_for('dashboard.data_klaster'))