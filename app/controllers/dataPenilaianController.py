from flask import render_template, request, redirect, url_for, flash, session
from app.models import Penilaian, Siswa, Kelas
from app.database import db
import pandas as pd
from io import StringIO

class DataPenilaianController:
    @staticmethod
    def _get_role_value(user_role):
        if hasattr(user_role, 'value'):
            return user_role.value
        return int(user_role) if user_role else None
    
    @staticmethod
    def _get_filtered_siswa(user_role, user_id):
        role_value = DataPenilaianController._get_role_value(user_role)
        
        if role_value == 1 or role_value == 2:
            return Siswa.query.all()
        elif role_value == 3:
            guru_classes = Kelas.query.filter_by(id_user=user_id).all()
            class_ids = [kelas.id_kelas for kelas in guru_classes]
            return Siswa.query.filter(Siswa.id_kelas.in_(class_ids)).all() if class_ids else []
        return []
    
    @staticmethod
    def _is_siswa_accessible(id_siswa, user_role, user_id):
        role_value = DataPenilaianController._get_role_value(user_role)
        
        if role_value == 1 or role_value == 2:
            return True
        elif role_value == 3:
            siswa = Siswa.query.get(id_siswa)
            if not siswa:
                return False
            return Kelas.query.filter_by(id_kelas=siswa.id_kelas, id_user=user_id).first() is not None
        return False
    
    @staticmethod
    def _get_filtered_penilaian(user_role, user_id):
        role_value = DataPenilaianController._get_role_value(user_role)
        
        if role_value == 1 or role_value == 2:
            return Penilaian.query.all()
        elif role_value == 3:
            guru_classes = Kelas.query.filter_by(id_user=user_id).all()
            class_ids = [kelas.id_kelas for kelas in guru_classes]
            return Penilaian.query.join(Siswa).filter(
                Siswa.id_kelas.in_(class_ids)
            ).all() if class_ids else []
        return []
    
    @staticmethod
    def index():
        user_role = session.get('user', {}).get('role')
        user_id = session.get('user', {}).get('id')
        
        penilaians = DataPenilaianController._get_filtered_penilaian(user_role, user_id)
        siswas = DataPenilaianController._get_filtered_siswa(user_role, user_id)
        
        return render_template('dashboard/data-penilaian.html', 
                             penilaians=penilaians, 
                             siswas=siswas)
    
    @staticmethod
    def create():
        user_role = session.get('user', {}).get('role')
        user_id = session.get('user', {}).get('id')
        
        if request.method == 'POST':
            try:
                id_siswa = request.form.get('id_siswa')
                
                if not DataPenilaianController._is_siswa_accessible(int(id_siswa), user_role, user_id):
                    flash('Anda tidak memiliki akses untuk menginputkan data siswa ini', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                rrgp = request.form.get('rrgp')
                rsp = request.form.get('rsp')
                rrgl = request.form.get('rrgl')
                rsl = request.form.get('rsl')
                jp = request.form.get('jp')
                
                existing = Penilaian.query.filter_by(id_siswa=id_siswa).first()
                
                if existing:
                    flash('Penilaian untuk siswa ini sudah ada', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                new_penilaian = Penilaian(
                    id_siswa=int(id_siswa),
                    rrgp=float(rrgp),
                    rsp=int(rsp),
                    rrgl=float(rrgl),
                    rsl=int(rsl),
                    jp=int(jp)
                )
                
                db.session.add(new_penilaian)
                db.session.commit()
                
                flash('Data penilaian berhasil ditambahkan', 'success')
                return redirect(url_for('dashboard.data_penilaian'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_penilaian'))
        
        return redirect(url_for('dashboard.data_penilaian'))
    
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
        user_role = session.get('user', {}).get('role')
        user_id = session.get('user', {}).get('id')
        
        if request.method == 'POST':
            try:
                file = request.files.get('file')
                
                if not file:
                    flash('File tidak dipilih', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                if not file.filename.endswith(('.xlsx', '.xls', '.csv')):
                    flash('Format file harus .xlsx, .xls, atau .csv', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                if file.filename.endswith('.csv'):
                    file_content = file.read().decode('utf-8-sig')
                    delimiter = DataPenilaianController._detect_delimiter(file_content)
                    df = pd.read_csv(StringIO(file_content), delimiter=delimiter)
                else:
                    df = pd.read_excel(file)
                
                df.columns = df.columns.str.strip()
                
                required_cols = ['ID Siswa', 'RRGP', 'RSP', 'RRGL', 'RSL', 'JP']
                if not all(col in df.columns for col in required_cols):
                    flash(f'File harus memiliki kolom: {", ".join(required_cols)}', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                imported = 0
                skipped = 0
                
                for index, row in df.iterrows():
                    try:
                        id_siswa = int(row['ID Siswa'])
                        
                        if not DataPenilaianController._is_siswa_accessible(id_siswa, user_role, user_id):
                            skipped += 1
                            continue
                        
                        rrgp = float(str(row['RRGP']).replace(',', '.'))
                        rsp = int(row['RSP'])
                        rrgl = float(str(row['RRGL']).replace(',', '.'))
                        rsl = int(row['RSL'])
                        jp = int(row['JP'])
                        
                        siswa = Siswa.query.get(id_siswa)
                        if not siswa:
                            skipped += 1
                            continue
                        
                        existing = Penilaian.query.filter_by(id_siswa=id_siswa).first()
                        
                        if existing:
                            skipped += 1
                            continue
                        
                        new_penilaian = Penilaian(
                            id_siswa=id_siswa,
                            rrgp=rrgp,
                            rsp=rsp,
                            rrgl=rrgl,
                            rsl=rsl,
                            jp=jp
                        )
                        db.session.add(new_penilaian)
                        imported += 1
                    except Exception as e:
                        skipped += 1
                        continue
                
                db.session.commit()
                flash(f'Import berhasil: {imported} data ditambahkan, {skipped} data dilewati', 'success')
                return redirect(url_for('dashboard.data_penilaian'))
            
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_penilaian'))
        
        return redirect(url_for('dashboard.data_penilaian'))
    
    @staticmethod
    def update(id):
        user_role = session.get('user', {}).get('role')
        user_id = session.get('user', {}).get('id')
        
        penilaian = Penilaian.query.get_or_404(id)
        
        if not DataPenilaianController._is_siswa_accessible(penilaian.id_siswa, user_role, user_id):
            flash('Anda tidak memiliki akses untuk mengedit penilaian siswa ini', 'danger')
            return redirect(url_for('dashboard.data_penilaian'))
        
        if request.method == 'POST':
            try:
                id_siswa = int(request.form.get('id_siswa'))
                
                if not DataPenilaianController._is_siswa_accessible(id_siswa, user_role, user_id):
                    flash('Anda tidak memiliki akses untuk menginputkan data siswa ini', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                siswa = Siswa.query.get(id_siswa)
                
                if not siswa:
                    flash('Siswa tidak ditemukan', 'danger')
                    return redirect(url_for('dashboard.data_penilaian'))
                
                penilaian.id_siswa = id_siswa
                penilaian.rrgp = float(request.form.get('rrgp'))
                penilaian.rsp = int(request.form.get('rsp'))
                penilaian.rrgl = float(request.form.get('rrgl'))
                penilaian.rsl = int(request.form.get('rsl'))
                penilaian.jp = int(request.form.get('jp'))
                
                db.session.commit()
                
                flash('Data penilaian berhasil diupdate', 'success')
                return redirect(url_for('dashboard.data_penilaian'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_penilaian'))
        
        siswas = DataPenilaianController._get_filtered_siswa(user_role, user_id)
        penilaians = DataPenilaianController._get_filtered_penilaian(user_role, user_id)
        
        return render_template('dashboard/data-penilaian.html', 
                             edit_penilaian=penilaian, 
                             penilaians=penilaians,
                             siswas=siswas)
    
    @staticmethod
    def delete(id):
        user_role = session.get('user', {}).get('role')
        user_id = session.get('user', {}).get('id')
        
        penilaian = Penilaian.query.get_or_404(id)
        
        if not DataPenilaianController._is_siswa_accessible(penilaian.id_siswa, user_role, user_id):
            flash('Anda tidak memiliki akses untuk menghapus penilaian siswa ini', 'danger')
            return redirect(url_for('dashboard.data_penilaian'))
        
        try:
            db.session.delete(penilaian)
            db.session.commit()
            flash('Data penilaian berhasil dihapus', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
        
        return redirect(url_for('dashboard.data_penilaian'))