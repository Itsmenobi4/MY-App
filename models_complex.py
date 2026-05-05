from database_complex import Database
from datetime import datetime
import re

class BaseModel:
    def __init__(self):
        self.db = Database()
    
    def validate_nik(self, nik):
        """Validasi NIK 16 digit"""
        return bool(re.match(r'^\d{16}$', nik))
    
    def validate_date(self, date_str):
        """Validasi format tanggal"""
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except:
            return False

class WargaModel(BaseModel):
    def tambah_warga(self, data):
        # Validasi NIK
        if not self.validate_nik(data[0]):
            return False, "NIK harus 16 digit angka!"
        
        # Cek duplikat NIK
        existing = self.db.fetch_one("SELECT id_warga FROM warga WHERE nik = %s", (data[0],))
        if existing:
            return False, "NIK sudah terdaftar!"
        
        query = """
            INSERT INTO warga (nik, no_kk, nama_lengkap, tempat_lahir, tanggal_lahir, 
            jenis_kelamin, alamat, rt, rw, status_hubungan_dalam_keluarga, 
            status_tinggal, no_telepon, pekerjaan, pendidikan_terakhir)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        result = self.db.execute_query(query, data)
        return result is not None, "Warga berhasil ditambahkan!" if result else "Gagal menambahkan warga"
    
    def lihat_semua_warga(self, rt=None):
        if rt:
            query = "SELECT * FROM warga WHERE rt = %s ORDER BY nama_lengkap"
            return self.db.fetch_all(query, (rt,))
        return self.db.fetch_all("SELECT * FROM warga ORDER BY rt, nama_lengkap")
    
    def cari_warga(self, keyword):
        query = """SELECT * FROM warga 
                   WHERE nama_lengkap LIKE %s 
                   OR nik LIKE %s 
                   OR no_telepon LIKE %s
                   OR alamat LIKE %s"""
        params = (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%', f'%{keyword}%')
        return self.db.fetch_all(query, params)
    
    def get_kepala_keluarga(self):
        return self.db.fetch_all("SELECT * FROM warga WHERE status_hubungan_dalam_keluarga = 'Kepala Keluarga'")
    
    def get_statistik_warga(self):
        stats = {}
        stats['total'] = len(self.lihat_semua_warga())
        stats['per_rt'] = self.db.fetch_all("SELECT rt, COUNT(*) as jumlah FROM warga GROUP BY rt")
        stats['per_jk'] = self.db.fetch_all("SELECT jenis_kelamin, COUNT(*) as jumlah FROM warga GROUP BY jenis_kelamin")
        stats['per_pendidikan'] = self.db.fetch_all("SELECT pendidikan_terakhir, COUNT(*) as jumlah FROM warga GROUP BY pendidikan_terakhir")
        return stats
    
    def update_warga(self, id_warga, data):
        query = """
            UPDATE warga SET nik=%s, no_kk=%s, nama_lengkap=%s, tempat_lahir=%s,
            tanggal_lahir=%s, jenis_kelamin=%s, alamat=%s, rt=%s, rw=%s,
            status_hubungan_dalam_keluarga=%s, no_telepon=%s, pekerjaan=%s,
            pendidikan_terakhir=%s WHERE id_warga=%s
        """
        result = self.db.execute_query(query, data + (id_warga,))
        return result is not None
    
    def hapus_warga(self, id_warga):
        # Cek apakah warga memiliki data terkait
        check = self.db.fetch_one("SELECT COUNT(*) as total FROM iuran_kas WHERE id_warga = %s", (id_warga,))
        if check and check['total'] > 0:
            return False, "Warga memiliki data iuran, tidak bisa dihapus!"
        
        result = self.db.execute_query("DELETE FROM warga WHERE id_warga = %s", (id_warga,))
        return result is not None, "Warga berhasil dihapus!" if result else "Gagal menghapus warga"

class KerjaBaktiModel(BaseModel):
    def tambah_kegiatan(self, data):
        if not self.validate_date(data[2]):  # tanggal
            return False, "Format tanggal salah!"
        
        query = """
            INSERT INTO kegiatan_kerja_bakti 
            (judul_kegiatan, deskripsi, tanggal, waktu_mulai, waktu_selesai, 
             lokasi, penanggung_jawab, target_peserta, created_by)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        result = self.db.execute_query(query, data)
        return result is not None, "Kegiatan berhasil ditambahkan!" if result else "Gagal menambahkan kegiatan"
    
    def lihat_kegiatan(self, status=None):
        query = "SELECT * FROM kegiatan_kerja_bakti ORDER BY tanggal DESC"
        return self.db.fetch_all(query)
    
    def get_kegiatan_coming(self):
        """Kegiatan yang akan datang"""
        return self.db.fetch_all("SELECT * FROM kegiatan_kerja_bakti WHERE tanggal >= CURDATE() ORDER BY tanggal")
    
    def absensi_massal(self, id_kegiatan, daftar_absensi):
        """Absensi massal untuk banyak warga"""
        success = 0
        for id_warga, status, keterangan in daftar_absensi:
            if self.absensi_kerja_bakti(id_kegiatan, id_warga, status, keterangan):
                success += 1
        return success
    
    def absensi_kerja_bakti(self, id_kegiatan, id_warga, status, keterangan=""):
        check = self.db.fetch_one(
            "SELECT * FROM kehadiran_kerja_bakti WHERE id_kegiatan = %s AND id_warga = %s", 
            (id_kegiatan, id_warga)
        )
        
        if check:
            query = "UPDATE kehadiran_kerja_bakti SET hadir = %s, keterangan = %s WHERE id_kegiatan = %s AND id_warga = %s"
            result = self.db.execute_query(query, (status, keterangan, id_kegiatan, id_warga))
        else:
            query = "INSERT INTO kehadiran_kerja_bakti (id_kegiatan, id_warga, hadir, keterangan) VALUES (%s, %s, %s, %s)"
            result = self.db.execute_query(query, (id_kegiatan, id_warga, status, keterangan))
        
        return result is not None
    
    def lihat_absensi(self, id_kegiatan):
        query = """
            SELECT w.nama_lengkap, w.rt, k.hadir, k.keterangan 
            FROM kehadiran_kerja_bakti k
            JOIN warga w ON k.id_warga = w.id_warga
            WHERE k.id_kegiatan = %s
            ORDER BY w.rt, w.nama_lengkap
        """
        return self.db.fetch_all(query, (id_kegiatan,))
    
    def get_rekap_absensi(self, id_kegiatan):
        """Rekap lengkap absensi dengan persentase"""
        data = self.lihat_absensi(id_kegiatan)
        if not data:
            return None
        
        total = len(data)
        hadir = sum(1 for d in data if d['hadir'] == 'Hadir')
        izin = sum(1 for d in data if d['hadir'] == 'Izin')
        sakit = sum(1 for d in data if d['hadir'] == 'Sakit')
        alfa = sum(1 for d in data if d['hadir'] == 'Alfa')
        
        return {
            'total': total,
            'hadir': hadir,
            'izin': izin,
            'sakit': sakit,
            'alfa': alfa,
            'persentase_kehadiran': round((hadir / total) * 100, 2) if total > 0 else 0
        }

class RondaModel(BaseModel):
    def tambah_jadwal(self, data):
        # Cek duplikat jadwal
        check = self.db.fetch_one(
            "SELECT id_jadwal FROM jadwal_ronda WHERE tanggal = %s AND shift = %s",
            (data[0], data[1])
        )
        if check:
            return False, "Jadwal sudah ada untuk tanggal dan shift tersebut!"
        
        query = """
            INSERT INTO jadwal_ronda (tanggal, shift, id_warga1, id_warga2, id_warga3)
            VALUES (%s, %s, %s, %s, %s)
        """
        result = self.db.execute_query(query, data)
        return result is not None, "Jadwal ronda berhasil ditambahkan!" if result else "Gagal menambahkan jadwal"
    
    def lihat_jadwal(self, tanggal=None, bulan=None):
        if tanggal:
            query = "SELECT * FROM jadwal_ronda WHERE tanggal = %s ORDER BY shift"
            results = self.db.fetch_all(query, (tanggal,))
        elif bulan:
            query = "SELECT * FROM jadwal_ronda WHERE MONTH(tanggal) = %s ORDER BY tanggal, shift"
            results = self.db.fetch_all(query, (bulan,))
        else:
            query = "SELECT * FROM jadwal_ronda ORDER BY tanggal DESC, shift"
            results = self.db.fetch_all(query)
        
        for r in results:
            w1 = self.db.fetch_one("SELECT nama_lengkap FROM warga WHERE id_warga = %s", (r['id_warga1'],))
            w2 = self.db.fetch_one("SELECT nama_lengkap FROM warga WHERE id_warga = %s", (r['id_warga2'],))
            r['petugas1'] = w1['nama_lengkap'] if w1 else '-'
            r['petugas2'] = w2['nama_lengkap'] if w2 else '-'
            if r['id_warga3']:
                w3 = self.db.fetch_one("SELECT nama_lengkap FROM warga WHERE id_warga = %s", (r['id_warga3'],))
                r['petugas3'] = w3['nama_lengkap'] if w3 else '-'
            else:
                r['petugas3'] = '-'
        return results
    
    def update_status(self, id_jadwal, status, catatan=None):
        query = "UPDATE jadwal_ronda SET status_terlaksana = %s, catatan = %s WHERE id_jadwal = %s"
        return self.db.execute_query(query, (status, catatan, id_jadwal))
    
    def get_jadwal_bulan_ini(self):
        return self.lihat_jadwal(bulan=datetime.now().month)

class KasModel(BaseModel):
    def tambah_iuran(self, data):
        # Cek apakah sudah bayar bulan ini
        check = self.db.fetch_one(
            "SELECT id_iuran FROM iuran_kas WHERE id_warga = %s AND bulan = %s",
            (data[0], data[1])
        )
        if check:
            return False, "Warga sudah membayar iuran bulan ini!"
        
        query = """
            INSERT INTO iuran_kas (id_warga, bulan, nominal_iuran, tanggal_bayar, status_pembayaran, diterima_oleh)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        result = self.db.execute_query(query, data)
        return result is not None, "Pembayaran iuran berhasil dicatat!" if result else "Gagal mencatat pembayaran"
    
    def laporan_iuran(self, bulan=None, rt=None):
        if bulan and rt:
            query = """
                SELECT w.nama_lengkap, w.rt, i.nominal_iuran, i.status_pembayaran, i.tanggal_bayar
                FROM iuran_kas i
                JOIN warga w ON i.id_warga = w.id_warga
                WHERE i.bulan = %s AND w.rt = %s
                ORDER BY w.nama_lengkap
            """
            return self.db.fetch_all(query, (bulan, rt))
        elif bulan:
            query = """
                SELECT w.nama_lengkap, w.rt, i.nominal_iuran, i.status_pembayaran, i.tanggal_bayar
                FROM iuran_kas i
                JOIN warga w ON i.id_warga = w.id_warga
                WHERE i.bulan = %s
                ORDER BY w.rt, w.nama_lengkap
            """
            return self.db.fetch_all(query, (bulan,))
        else:
            query = """
                SELECT w.nama_lengkap, w.rt, i.bulan, i.nominal_iuran, i.status_pembayaran
                FROM iuran_kas i
                JOIN warga w ON i.id_warga = w.id_warga
                ORDER BY i.bulan DESC, w.rt
            """
            return self.db.fetch_all(query)
    
    def get_laporan_keuangan(self, bulan=None):
        """Laporan keuangan lengkap"""
        report = {}
        
        if bulan:
            # Total pemasukan
            result = self.db.fetch_one(
                "SELECT SUM(nominal_iuran) as total FROM iuran_kas WHERE bulan = %s AND status_pembayaran = 'Lunas'",
                (bulan,)
            )
            report['pemasukan'] = result['total'] if result else 0
            
            # Total warga
            total_warga = self.db.fetch_one("SELECT COUNT(*) as total FROM warga")
            report['total_warga'] = total_warga['total'] if total_warga else 0
            
            # Warga yang sudah bayar
            sudah_bayar = self.db.fetch_one(
                "SELECT COUNT(DISTINCT id_warga) as total FROM iuran_kas WHERE bulan = %s AND status_pembayaran = 'Lunas'",
                (bulan,)
            )
            report['sudah_bayar'] = sudah_bayar['total'] if sudah_bayar else 0
            report['belum_bayar'] = report['total_warga'] - report['sudah_bayar']
            
            # Persentase
            report['persentase'] = round((report['sudah_bayar'] / report['total_warga']) * 100, 2) if report['total_warga'] > 0 else 0
        
        return report
    
    def get_all_bulan(self):
        return self.db.fetch_all("SELECT DISTINCT bulan FROM iuran_kas ORDER BY bulan DESC")

class PengumumanModel(BaseModel):
    def tambah_pengumuman(self, data):
        query = """
            INSERT INTO pengumuman (judul, isi, tanggal_berlaku, tanggal_berakhir, prioritas, dibuat_oleh)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        result = self.db.execute_query(query, data)
        return result is not None, "Pengumuman berhasil ditambahkan!" if result else "Gagal menambahkan pengumuman"
    
    def lihat_pengumuman(self, prioritas=None):
        if prioritas:
            return self.db.fetch_all(
                "SELECT * FROM pengumuman WHERE prioritas = %s ORDER BY tanggal_dibuat DESC",
                (prioritas,)
            )
        return self.db.fetch_all("SELECT * FROM pengumuman ORDER BY tanggal_dibuat DESC")
    
    def get_pengumuman_aktif(self):
        """Pengumuman yang masih berlaku"""
        return self.db.fetch_all("""
            SELECT * FROM pengumuman 
            WHERE tanggal_berlaku <= CURDATE() 
            AND (tanggal_berakhir IS NULL OR tanggal_berakhir >= CURDATE())
            ORDER BY 
                CASE prioritas 
                    WHEN 'Darurat' THEN 1 
                    WHEN 'Penting' THEN 2 
                    ELSE 3 
                END,
                tanggal_dibuat DESC
        """)
    
    def hapus_pengumuman(self, id_pengumuman):
        result = self.db.execute_query("DELETE FROM pengumuman WHERE id_pengumuman = %s", (id_pengumuman,))
        return result is not None