from flask import render_template, request, redirect, url_for, flash
from app.models import User
from app.database import db

class DataGuruController:
    @staticmethod
    def index():
        users = User.query.order_by(User.role.asc()).all()
        return render_template('dashboard/data-guru.html', users=users)
    
    @staticmethod
    def create():
        if request.method == 'POST':
            try:
                username = request.form.get('username')
                password = request.form.get('password')
                nama_user = request.form.get('nama_user')
                role = request.form.get('role')
                
                existing = User.query.filter_by(username=username).first()
                if existing:
                    flash('Username sudah terdaftar', 'danger')
                    return redirect(url_for('dashboard.data_guru'))
                
                new_user = User(
                    username=username,
                    password=password,
                    nama_user=nama_user,
                    role=int(role)
                )
                
                db.session.add(new_user)
                db.session.commit()
                
                flash('Data user berhasil ditambahkan', 'success')
                return redirect(url_for('dashboard.data_guru'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_guru'))
        
        return redirect(url_for('dashboard.data_guru'))
    
    @staticmethod
    def update(id):
        user = User.query.get_or_404(id)
        
        if request.method == 'POST':
            try:
                user.username = request.form.get('username')
                user.password = request.form.get('password')
                user.nama_user = request.form.get('nama_user')
                user.role = int(request.form.get('role'))
                
                db.session.commit()
                
                flash('Data user berhasil diupdate', 'success')
                return redirect(url_for('dashboard.data_guru'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error: {str(e)}', 'danger')
                return redirect(url_for('dashboard.data_guru'))
        
        return render_template('dashboard/data-guru.html', edit_user=user, users=User.query.order_by(User.role.asc()).all())
    
    @staticmethod
    def delete(id):
        user = User.query.get_or_404(id)
        try:
            db.session.delete(user)
            db.session.commit()
            flash('Data user berhasil dihapus', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
        
        return redirect(url_for('dashboard.data_guru'))