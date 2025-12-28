from flask import Blueprint, render_template, request, session
from flask_login import current_user
from app.controllers.dashboardController import DashboardController
from app.controllers.dataGuruController import DataGuruController
from app.controllers.dataKelasController import DataKelasController
from app.controllers.dataSiswaController import DataSiswaController
from app.controllers.dataPenilaianController import DataPenilaianController
from app.controllers.klasterController import DataKlasterController
from app.controllers.kmeansController import KMeansController
from app.controllers.HasilKMeansController import HasilKMeansController
from app.controllers.authController import AuthController
from app.middleware.auth_middleware import login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def home():
    if session.get('user'):
        return DashboardController.index()
    return AuthController.login()

@dashboard_bp.route('/dashboard')
@login_required
def index():
    return DashboardController.index()

@dashboard_bp.route('/dashboard/data/guru', methods=['GET', 'POST'])
@login_required
def data_guru():
    if request.method == 'POST':
        return DataGuruController.create()
    return DataGuruController.index()

@dashboard_bp.route('/dashboard/data/guru/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_guru(id):
    return DataGuruController.update(id)

@dashboard_bp.route('/dashboard/data/guru/delete/<int:id>')
@login_required
def delete_guru(id):
    return DataGuruController.delete(id)

@dashboard_bp.route('/dashboard/data/kelas', methods=['GET', 'POST'])
@login_required
def data_kelas():
    if request.method == 'POST':
        return DataKelasController.create()
    return DataKelasController.index()

@dashboard_bp.route('/dashboard/data/kelas/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_kelas(id):
    return DataKelasController.update(id)

@dashboard_bp.route('/dashboard/data/kelas/delete/<int:id>')
@login_required
def delete_kelas(id):
    return DataKelasController.delete(id)

@dashboard_bp.route('/dashboard/data/siswa', methods=['GET', 'POST'])
@login_required
def data_siswa():
    if request.method == 'POST':
        return DataSiswaController.create()
    return DataSiswaController.index()

@dashboard_bp.route('/dashboard/data/siswa/import', methods=['POST'])
@login_required
def import_siswa():
    return DataSiswaController.import_excel()

@dashboard_bp.route('/dashboard/data/siswa/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_siswa(id):
    return DataSiswaController.update(id)

@dashboard_bp.route('/dashboard/data/siswa/delete/<int:id>')
@login_required
def delete_siswa(id):
    return DataSiswaController.delete(id)

@dashboard_bp.route('/dashboard/data/penilaian', methods=['GET', 'POST'])
@login_required
def data_penilaian():
    if request.method == 'POST':
        return DataPenilaianController.create()
    return DataPenilaianController.index()

@dashboard_bp.route('/dashboard/data/penilaian/import', methods=['POST'])
@login_required
def import_penilaian():
    return DataPenilaianController.import_excel()

@dashboard_bp.route('/dashboard/data/penilaian/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_penilaian(id):
    return DataPenilaianController.update(id)

@dashboard_bp.route('/dashboard/data/penilaian/delete/<int:id>')
@login_required
def delete_penilaian(id):
    return DataPenilaianController.delete(id)

@dashboard_bp.route('/dashboard/klasterilisasi/klaster', methods=['GET', 'POST'])
@login_required
def data_klaster():
    if request.method == 'POST':
        return DataKlasterController.create()
    return DataKlasterController.index()

@dashboard_bp.route('/dashboard/klasterilisasi/klaster/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_klaster(id):
    return DataKlasterController.update(id)

@dashboard_bp.route('/dashboard/klasterilisasi/klaster/delete/<int:id>')
@login_required
def delete_klaster(id):
    return DataKlasterController.delete(id)

@dashboard_bp.route('/dashboard/klasterilisasi/K-Means', methods=['GET', 'POST'])
@login_required
def kmeans():
    return KMeansController.index()

@dashboard_bp.route('/dashboard/kmeans/process', methods=['POST'])
@login_required
def kmeans_process():
    return KMeansController.process_kmeans()

@dashboard_bp.route('/dashboard/kmeans/save', methods=['POST'])
@login_required
def kmeans_save():
    return KMeansController.save_results()

@dashboard_bp.route('/dashboard/kmeans/update-centroid', methods=['POST'])
@login_required
def kmeans_update_centroid():
    return KMeansController.update_centroid()

@dashboard_bp.route('/dashboard/laporan/K-Means')
@login_required
def hasil_kmeans():
    return HasilKMeansController.index()

@dashboard_bp.route('/dashboard/laporan/K-Means/cetak')
@login_required
def hasil_kmeans_print():
    from app.models import Hasil, Penilaian, Siswa, Klaster
    
    klaster_filter = request.args.get('klaster', '')
    hasil_list = []
    
    if klaster_filter:
        hasil_query = Hasil.query.filter_by(id_klaster=klaster_filter).all()
    else:
        hasil_query = Hasil.query.all()
    
    for hasil in hasil_query:
        penilaian = hasil.penilaian
        siswa = penilaian.siswa
        klaster = hasil.klaster
        
        hasil_list.append({
            'id_hasil': hasil.id_hasil,
            'nisn': siswa.nisn,
            'nama_siswa': siswa.nama_siswa,
            'kelas': siswa.kelas.kelas,
            'rrgp': penilaian.rrgp,
            'rsp': penilaian.rsp,
            'rrgl': penilaian.rrgl,
            'rsl': penilaian.rsl,
            'jp': penilaian.jp,
            'keterangan': klaster.keterangan
        })

    jumlah_tinggi = 0
    jumlah_sedang = 0
    jumlah_rendah = 0
    
    if not klaster_filter:  
        jumlah_tinggi = len([d for d in hasil_list if d['keterangan'] == "Berprestasi Tinggi"])
        jumlah_sedang = len([d for d in hasil_list if d['keterangan'] == "Berprestasi Sedang"])
        jumlah_rendah = len([d for d in hasil_list if d['keterangan'] == "Berprestasi Rendah"])

    return render_template(
        'report/hasil-kmeans-print.html',
        hasil_list=hasil_list,
        klaster_filter=klaster_filter,
        jumlah_tinggi=jumlah_tinggi,
        jumlah_sedang=jumlah_sedang,
        jumlah_rendah=jumlah_rendah
    )
