from flask import render_template, request, redirect, url_for, flash, session, jsonify
from app.models import Penilaian, Klaster, Hasil, Siswa
from app.database import db
import json
from math import sqrt

class KMeansController:
    @staticmethod
    def normalize_ranking(ranking):
        if 1 <= ranking <= 5:
            return 100
        elif 6 <= ranking <= 15:
            return 75
        elif 16 <= ranking <= 25:
            return 50
        elif 26 <= ranking <= 35:
            return 25
        else:
            return 0
    
    @staticmethod
    def normalize_prestasi(jp):
        if jp == 0:
            return 100
        elif 1 <= jp <= 5:
            return 80
        elif 6 <= jp <= 10:
            return 60
        elif 11 <= jp <= 15:
            return 40
        elif 16 <= jp <= 20:
            return 20
        else:
            return 0

    @staticmethod
    def get_normalized_data():
        """
        PERBAIKAN: Gunakan data RAW tanpa normalisasi untuk K2, K4, K5
        Hanya K1 dan K3 yang sudah dalam skala yang sama
        """
        penilaians = Penilaian.query.join(Penilaian.siswa).order_by(Siswa.nama_siswa).all()
        
        data = []
        for p in penilaians:
            data.append({
                'id_penilaian': p.id_penilaian,
                'id_siswa': p.id_siswa,
                'nama_siswa': p.siswa.nama_siswa,
                'k1': round(float(p.rrgp), 3),
                'k2': round(KMeansController.normalize_ranking(float(p.rsp)), 3),
                'k3': round(float(p.rrgl), 3),
                'k4': round(KMeansController.normalize_ranking(float(p.rsl)), 3),
                'k5': round(KMeansController.normalize_prestasi(float(p.jp)), 3),
                'rrgp_original': p.rrgp,
                'rsp_original': p.rsp,
                'rrgl_original': p.rrgl,
                'rsl_original': p.rsl,
                'jp_original': p.jp
            })
        return data
    
    @staticmethod
    def index():
        penilaians = Penilaian.query.all()
        klasters = Klaster.query.order_by(Klaster.id_klaster).all()
        
        penilaians_data = KMeansController.get_normalized_data()
        
        klasters_data = []
        for k in klasters:
            klasters_data.append({
                'id_klaster': k.id_klaster,
                'klaster': k.klaster,
                'keterangan': k.keterangan
            })
        
        initial_centroids = {}
        if len(penilaians_data) > 44:
            initial_centroids = {
                '1': penilaians_data[6]['id_penilaian'],
                '2': penilaians_data[16]['id_penilaian'],
                '4': penilaians_data[44]['id_penilaian']
            }
            print(f"\nInitial centroids (index 6, 16, 44):")
            print(f"  1: {penilaians_data[6]['nama_siswa']} (id={initial_centroids['1']})")
            print(f"  2: {penilaians_data[16]['nama_siswa']} (id={initial_centroids['2']})")
            print(f"  4: {penilaians_data[44]['nama_siswa']} (id={initial_centroids['4']})")
        
        if 'kmeans_state' not in session:
            session['kmeans_state'] = None
        
        return render_template('dashboard/k-means.html', 
                             penilaians=penilaians_data,
                             klasters=klasters_data,
                             initial_centroids=initial_centroids)
    
    @staticmethod
    def euclidean_distance(point1, point2):
        return round(sqrt(sum((a - b) ** 2 for a, b in zip(point1, point2))), 3)

    @staticmethod
    def process_kmeans():
        try:
            data = json.loads(request.form.get('data'))
            centroid_selections = json.loads(request.form.get('centroid_selections'))
            
            klasters = Klaster.query.order_by(Klaster.id_klaster).all()
            
            attributes = ['k1', 'k2', 'k3', 'k4', 'k5']
            penilaians_data = data
            
            centroids = {}
            centroid_info = {}
            
            for klaster_id_str, penilaian_id in centroid_selections.items():
                klaster_id = int(klaster_id_str)
                if penilaian_id:
                    p = next((x for x in penilaians_data if x['id_penilaian'] == int(penilaian_id)), None)
                    if p:
                        print(f"\nDebug Centroid Klaster {klaster_id}:")
                        print(f"Siswa: {p['nama_siswa']}")
                        print(f"K1: {p['k1']}, K2: {p['k2']}, K3: {p['k3']}, K4: {p['k4']}, K5: {p['k5']}")
                        
                        centroids[klaster_id] = [p['k1'], p['k2'], p['k3'], p['k4'], p['k5']]
                        centroid_info[klaster_id] = {
                            'nama_siswa': p['nama_siswa'],
                            'id_penilaian': p['id_penilaian']
                        }
                else:
                    centroids[klaster_id] = [0, 0, 0, 0, 0]
            
            print(f"\nCentroids Awal: {centroids}")
            
            assignments = {k: [] for k in centroids.keys()}
            
            for p in penilaians_data:
                point = [p['k1'], p['k2'], p['k3'], p['k4'], p['k5']]
                distances = {}
                distances_raw = {}
                
                for klaster_id, centroid in centroids.items():
                    dist_raw = sqrt(sum((a - b) ** 2 for a, b in zip(point, centroid)))
                    distances_raw[klaster_id] = dist_raw
                    distances[klaster_id] = round(dist_raw, 3)
                
                nearest_klaster = min(distances_raw.items(), key=lambda x: (x[1], x[0]))[0]
                assignments[nearest_klaster].append({
                    'id_penilaian': p['id_penilaian'],
                    'id_siswa': p['id_siswa'],
                    'nama_siswa': p['nama_siswa'],
                    'k1': p['k1'],
                    'k2': p['k2'],
                    'k3': p['k3'],
                    'k4': p['k4'],
                    'k5': p['k5'],
                    'distances': distances
                })
            
            print("\n=== DEBUG ITERASI 0 - CARI TIE (diff < 1.0) ===")
            for p in penilaians_data:
                point = [p['k1'], p['k2'], p['k3'], p['k4'], p['k5']]
                distances_raw = {}
                
                for klaster_id, centroid in centroids.items():
                    dist_raw = sqrt(sum((a - b) ** 2 for a, b in zip(point, centroid)))
                    distances_raw[klaster_id] = dist_raw
                
                distances_sorted = sorted(distances_raw.items(), key=lambda x: x[1])
                if len(distances_sorted) >= 2:
                    dist1, dist2 = distances_sorted[0][1], distances_sorted[1][1]
                    diff = abs(dist1 - dist2)
                    if diff < 1.0:
                        nearest = min(distances_raw.items(), key=lambda x: (x[1], x[0]))[0]
                        print(f"{p['nama_siswa']}: distances={{{1}: {distances_raw[1]:.4f}, {2}: {distances_raw[2]:.4f}, {4}: {distances_raw[4]:.4f}}}, diff={diff:.4f}, assigned={nearest}")
            
            print(f"\n=== DEBUG ITERASI 0 - SUMMARY ===")
            for klaster_id in sorted(assignments.keys()):
                print(f"Klaster {klaster_id}: {len(assignments[klaster_id])} siswa")
            
            print("\n=== DEBUG ITERASI 0 - SEMUA SISWA ===")
            for idx, p in enumerate(penilaians_data):
                point = [p['k1'], p['k2'], p['k3'], p['k4'], p['k5']]
                distances = {}
                distances_raw = {}
                for klaster_id, centroid in centroids.items():
                    dist_raw = sqrt(sum((a - b) ** 2 for a, b in zip(point, centroid)))
                    distances_raw[klaster_id] = dist_raw
                nearest = min(distances_raw.items(), key=lambda x: (x[1], x[0]))[0]
                print(f"{idx}: {p['nama_siswa']} -> Klaster {nearest}")
            
            kmeans_state = {
                'centroids': centroids,
                'assignments': assignments,
                'centroid_info': centroid_info,
                'data': penilaians_data,
                'iteration': 0,
                'converged': False,
                'max_iterations': 10
            }
            
            session['kmeans_state'] = kmeans_state
            session.modified = True
            
            print("Session saved with centroids:", centroids)
            
            return jsonify({
                'success': True,
                'iteration': 0,
                'converged': False,
                'assignments': assignments,
                'centroids': centroids
            })
        except Exception as e:
            import traceback
            traceback.print_exc()
            return jsonify({'success': False, 'error': str(e)}), 400
    
    @staticmethod
    def update_centroid():
        try:
            print("Session keys:", session.keys())
            
            if 'kmeans_state' not in session:
                return jsonify({'success': False, 'error': 'Session tidak ditemukan. Jalankan proses terlebih dahulu'}), 400
            
            state = session.get('kmeans_state')
            if not state:
                return jsonify({'success': False, 'error': 'State kosong. Jalankan proses terlebih dahulu'}), 400
            
            centroids = state.get('centroids', {})
            penilaians_data = state.get('data', [])
            
            if not centroids or not penilaians_data:
                return jsonify({'success': False, 'error': 'Data tidak lengkap'}), 400
            
            attributes = ['k1', 'k2', 'k3', 'k4', 'k5']
            
            old_centroids = {k: v[:] for k, v in centroids.items()}
            assignments = {k: [] for k in centroids.keys()}
            
            for p in penilaians_data:
                point = [p[attr] for attr in attributes]
                distances = {}
                distances_raw = {}
                
                for klaster_id, centroid in centroids.items():
                    dist_raw = sqrt(sum((a - b) ** 2 for a, b in zip(point, centroid)))
                    distances_raw[klaster_id] = dist_raw
                    distances[klaster_id] = dist_raw
                
                nearest_klaster = min(distances_raw.items(), key=lambda x: (x[1], x[0]))[0]
                assignments[nearest_klaster].append({
                    'id_penilaian': p['id_penilaian'],
                    'id_siswa': p['id_siswa'],
                    'nama_siswa': p['nama_siswa'],
                    'k1': p['k1'],
                    'k2': p['k2'],
                    'k3': p['k3'],
                    'k4': p['k4'],
                    'k5': p['k5'],
                    'distances': distances
                })
            
            # ✅ PERBAIKAN: Simpan centroid dengan presisi penuh, jangan bulatkan di sini
            for klaster_id in centroids.keys():
                if assignments[klaster_id]:
                    new_centroid = []
                    members_info = []
                    
                    for attr in ['k1', 'k2', 'k3', 'k4', 'k5']:
                        values = [float(item[attr]) for item in assignments[klaster_id]]
                        
                        if values:
                            avg = sum(values) / len(values)
                            new_centroid.append(avg)  # ✅ JANGAN BULATKAN DI SINI!
                        else:
                            attr_idx = ['k1', 'k2', 'k3', 'k4', 'k5'].index(attr)
                            new_centroid.append(centroids[klaster_id][attr_idx])
                    
                    print(f"\nCentroid C{klaster_id} update:")
                    print(f"Old: {[round(x, 2) for x in old_centroids[klaster_id]]}")
                    print(f"New (full precision): {new_centroid}")
                    print(f"New (rounded for display): {[round(x, 2) for x in new_centroid]}")
                    print(f"Members: {len(assignments[klaster_id])} siswa")
                    print(f"Member names: {[item['nama_siswa'] for item in assignments[klaster_id]]}")
                    
                    centroids[klaster_id] = new_centroid
                    
            convergence = all(
                abs(centroids[k][i] - old_centroids[k][i]) < 0.01 
                for k in centroids.keys() 
                for i in range(len(centroids[k]))
            )
            
            state['iteration'] += 1
            state['converged'] = convergence
            state['assignments'] = assignments
            state['centroids'] = centroids
            
            session['kmeans_state'] = state
            session.modified = True
            
            return jsonify({
                'success': True,
                'iteration': state['iteration'],
                'converged': convergence,
                'assignments': assignments,
                'centroids': {k: [round(v, 2) for v in vals] for k, vals in centroids.items()}  # ✅ Hanya bulatkan saat response
            })
        except Exception as e:
            import traceback
            traceback.print_exc()
            return jsonify({'success': False, 'error': str(e)}), 400
    
    @staticmethod
    def save_results():
        try:
            if 'kmeans_state' not in session:
                return jsonify({'success': False, 'error': 'Tidak ada hasil untuk disimpan'}), 400
            
            state = session.get('kmeans_state')
            if not state:
                return jsonify({'success': False, 'error': 'Tidak ada hasil untuk disimpan'}), 400
            
            assignments = state.get('assignments', {})
            
            for klaster_id, items in assignments.items():
                for item in items:
                    hasil = Hasil.query.filter_by(id_penilaian=item['id_penilaian']).first()
                    
                    if hasil:
                        hasil.id_klaster = int(klaster_id)
                    else:
                        hasil = Hasil(
                            id_penilaian=item['id_penilaian'],
                            id_klaster=int(klaster_id)
                        )
                        db.session.add(hasil)
            
            db.session.commit()
            
            return jsonify({'success': True, 'message': 'Hasil K-Means berhasil disimpan'})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400