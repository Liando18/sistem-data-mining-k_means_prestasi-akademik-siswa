from flask import render_template, request, redirect, url_for, flash
from app.models import Siswa, Kelas
from app.database import db
import pandas as pd
from io import BytesIO, StringIO

class DataSiswaController:
    @staticmethod
    def index():
        siswas = Siswa.query.all()
        kelas_list = Kelas.query.all()
        return render_template('dashboard/data-siswa.html', siswas=siswas, kelas_list=kelas_list)
    
    @staticmethod
    def create():
        if request.method == 'POST':
            try:
                nisn = request.form.get('nisn')
                nama_siswa = request.form.get('nama_siswa')
                id_kelas = request.form.get('id_kelas')
                
                existing = Siswa.query.filter_by(nisn=nisn).first()
                if existing:
                    flash('NISN sudah terdaftar', 'danger')
                    return redirect(url_for('dashboard.data_siswa'))
                
                new_siswa = Siswa(
                    nisn=nisn,
                    nama_siswa=nama_siswa,
                    id_kelas=int(id_kelas)
                )
                
                db.session.add(new_siswa)
                db.session.commit()
                
                flash('Data siswa berhasil ditambahkan', 'success')
                return redirect(url_for('dashboard.data_siswa'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_siswa'))
        
        return redirect(url_for('dashboard.data_siswa'))
    
    @staticmethod
    def _detect_delimiter(file_content):
        lines = file_content.split('\n')[:5]
        
        comma_count = sum(line.count(',') for line in lines)
        semicolon_count = sum(line.count(';') for line in lines)
        
        if semicolon_count > comma_count:
            return ';'
        return ','
    
    @staticmethod
    def import_excel():
        if request.method == 'POST':
            try:
                file = request.files.get('file')
                
                if not file:
                    flash('File tidak dipilih', 'danger')
                    return redirect(url_for('dashboard.data_siswa'))
                
                if not file.filename.endswith(('.xlsx', '.xls', '.csv')):
                    flash('Format file harus .xlsx, .xls, atau .csv', 'danger')
                    return redirect(url_for('dashboard.data_siswa'))
                
                if file.filename.endswith('.csv'):
                    file_content = file.read().decode('utf-8-sig')
                    delimiter = DataSiswaController._detect_delimiter(file_content)
                    df = pd.read_csv(StringIO(file_content), delimiter=delimiter)
                else:
                    df = pd.read_excel(file)
                
                df.columns = df.columns.str.strip()
                
                required_cols = ['NISN', 'Nama Siswa', 'ID Kelas']
                if not all(col in df.columns for col in required_cols):
                    flash(f'File harus memiliki kolom: {", ".join(required_cols)}', 'danger')
                    return redirect(url_for('dashboard.data_siswa'))
                
                imported = 0
                skipped = 0
                
                for index, row in df.iterrows():
                    try:
                        nisn = str(row['NISN']).strip()
                        nama = str(row['Nama Siswa']).strip()
                        id_kelas = int(row['ID Kelas'])
                        
                        existing = Siswa.query.filter_by(nisn=nisn).first()
                        if existing:
                            skipped += 1
                            continue
                        
                        kelas = Kelas.query.get(id_kelas)
                        if not kelas:
                            skipped += 1
                            continue
                        
                        new_siswa = Siswa(
                            nisn=nisn,
                            nama_siswa=nama,
                            id_kelas=id_kelas
                        )
                        db.session.add(new_siswa)
                        imported += 1
                    except Exception as e:
                        skipped += 1
                        continue
                
                db.session.commit()
                flash(f'Import berhasil: {imported} data ditambahkan, {skipped} data dilewati', 'success')
                return redirect(url_for('dashboard.data_siswa'))
            
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_siswa'))
        
        return redirect(url_for('dashboard.data_siswa'))
    
    @staticmethod
    def update(id):
        siswa = Siswa.query.get_or_404(id)
        
        if request.method == 'POST':
            try:
                siswa.nisn = request.form.get('nisn')
                siswa.nama_siswa = request.form.get('nama_siswa')
                siswa.id_kelas = int(request.form.get('id_kelas'))
                
                db.session.commit()
                
                flash('Data siswa berhasil diupdate', 'success')
                return redirect(url_for('dashboard.data_siswa'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_siswa'))
        
        kelas_list = Kelas.query.all()
        siswas = Siswa.query.all()
        return render_template('dashboard/data-siswa.html', edit_siswa=siswa, siswas=siswas, kelas_list=kelas_list)
    
    @staticmethod
    def delete(id):
        siswa = Siswa.query.get_or_404(id)
        try:
            db.session.delete(siswa)
            db.session.commit()
            flash('Data siswa berhasil dihapus', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
        
        return redirect(url_for('dashboard.data_siswa'))