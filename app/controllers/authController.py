from flask import render_template, request, redirect, url_for, flash, session
from app.models import User

class AuthController:
    @staticmethod
    def login():
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')

            try:
                user = User.query.filter_by(username=username).first()

                if user and user.password == password:
                    session['user'] = {
                        "id": user.id_user,
                        "username": user.username,
                        "nama": user.nama_user,
                        "role": user.role
                    }

                    flash('✅ Login berhasil!', 'success')
                    return redirect(url_for('dashboard.index'))

                else:
                    flash('❌ Username atau password salah', 'danger')

            except Exception as e:
                flash(f'❌ Error: {str(e)}', 'danger')

        return render_template('auth/login.html')

    @staticmethod
    def logout():
        session.clear()
        flash('✅ Logout berhasil', 'success')
        return redirect(url_for('auth.login'))
