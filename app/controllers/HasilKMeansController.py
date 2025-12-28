from flask import render_template, request, redirect, url_for
from app.models import Hasil, Klaster, Penilaian, Siswa
from app.database import db

class HasilKMeansController:
    @staticmethod
    def index():
        klasters = Klaster.query.order_by(Klaster.klaster).all()
        hasil_list = []
        
        klaster_filter = request.args.get('klaster', '')
        
        if klaster_filter and klaster_filter != '':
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
        
        return render_template('dashboard/hasil-kmeans.html', 
                             hasil_list=hasil_list,
                             klasters=klasters,
                             selected_klaster=klaster_filter)