import os
from datetime import datetime
from models_complex import WargaModel, KerjaBaktiModel, RondaModel, KasModel

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    print("=" * 60)
    print(f"  APLIKASI MANAJEMEN RT/RW - {title}")
    print("=" * 60)

def menu_utama():
    while True:
        clear_screen()
        print_header("MENU UTAMA")
        print("""
┌────────────────────────────────────────────────┐
│  1. 📋 Data Penduduk (Warga)                   │
│  2. 🧹 Kegiatan & Kerja Bakti                  │
│  3. 🚨 Jadwal Ronda                            │
│  4. 💰 Kas & Iuran Warga                       │
│  5. 📢 Pengumuman                              │
│  0. ❌ Keluar Aplikasi                         │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-5): ")
        
        if pilihan == '1':
            menu_warga()
        elif pilihan == '2':
            menu_kerja_bakti()
        elif pilihan == '3':
            menu_ronda()
        elif pilihan == '4':
            menu_kas()
        elif pilihan == '5':
            menu_pengumuman()
        elif pilihan == '0':
            print("\nTerima kasih telah menggunakan aplikasi ini.")
            break
        else:
            input("\nPilihan tidak valid! Tekan Enter untuk melanjutkan...")

def menu_warga():
    warga = WargaModel()
    
    while True:
        clear_screen()
        print_header("DATA PENDUDUK (WARGA)")
        print("""
┌────────────────────────────────────────────────┐
│  1. Lihat Semua Warga                          │
│  2. Tambah Warga Baru                          │
│  3. Cari Warga                                 │
│  4. Hapus Warga                                │
│  0. Kembali                                    │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-4): ")
        
        if pilihan == '1':
            warga.lihat_semua_warga()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '2':
            print("\n📝 TAMBAH WARGA BARU")
            nik = input("NIK (16 digit): ")
            no_kk = input("No KK: ")
            nama = input("Nama Lengkap: ")
            tempat_lahir = input("Tempat Lahir: ")
            tgl_lahir = input("Tanggal Lahir (YYYY-MM-DD): ")
            jk = input("Jenis Kelamin (L/P): ").upper()
            alamat = input("Alamat: ")
            rt = input("RT: ")
            rw = input("RW: ")
            status_keluarga = input("Status dalam Keluarga (Kepala Keluarga/Istri/Anak/dll): ")
            no_telp = input("No Telepon: ")
            pekerjaan = input("Pekerjaan: ")
            pendidikan = input("Pendidikan Terakhir: ")
            
            data = (nik, no_kk, nama, tempat_lahir, tgl_lahir, jk, alamat, rt, rw, 
                   status_keluarga, 'Menetap', no_telp, pekerjaan, pendidikan)
            
            if warga.tambah_warga(data):
                print("✓ Warga berhasil ditambahkan!")
            else:
                print("✗ Gagal menambahkan warga.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '3':
            keyword = input("Masukkan nama atau NIK: ")
            warga.cari_warga(keyword)
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '4':
            warga.lihat_semua_warga()
            id_warga = input("\nMasukkan ID warga yang akan dihapus: ")
            if input(f"Yakin hapus warga ID {id_warga}? (y/n): ").lower() == 'y':
                if warga.hapus_warga(id_warga):
                    print("✓ Warga berhasil dihapus!")
                else:
                    print("✗ Gagal menghapus warga.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '0':
            break

def menu_kerja_bakti():
    kerja = KerjaBaktiModel()
    warga = WargaModel()
    
    while True:
        clear_screen()
        print_header("KEGIATAN & KERJA BAKTI")
        print("""
┌────────────────────────────────────────────────┐
│  1. Lihat Semua Kegiatan Kerja Bakti           │
│  2. Tambah Kegiatan Baru                       │
│  3. Input Absensi Kerja Bakti                  │
│  4. Lihat Absensi Kegiatan                     │
│  0. Kembali                                    │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-4): ")
        
        if pilihan == '1':
            kerja.lihat_kegiatan()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '2':
            print("\n📝 TAMBAH KEGIATAN KERJA BAKTI")
            judul = input("Judul Kegiatan: ")
            deskripsi = input("Deskripsi: ")
            tanggal = input("Tanggal (YYYY-MM-DD): ")
            waktu_mulai = input("Waktu Mulai (HH:MM:SS): ")
            waktu_selesai = input("Waktu Selesai (HH:MM:SS): ")
            lokasi = input("Lokasi: ")
            penanggung_jawab = input("Penanggung Jawab: ")
            target = input("Target Peserta: ")
            created_by = input("ID Pembuat (lihat menu warga): ")
            
            data = (judul, deskripsi, tanggal, waktu_mulai, waktu_selesai, lokasi, penanggung_jawab, target, created_by)
            if kerja.tambah_kegiatan(data):
                print("✓ Kegiatan berhasil ditambahkan!")
            else:
                print("✗ Gagal menambahkan kegiatan.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '3':
            kerja.lihat_kegiatan()
            id_keg = input("\nMasukkan ID Kegiatan: ")
            print("\n📋 DAFTAR WARGA")
            warga.lihat_semua_warga()
            id_warga = input("\nMasukkan ID Warga: ")
            print("\nStatus Kehadiran:")
            print("1. Hadir")
            print("2. Izin")
            print("3. Sakit")
            print("4. Alfa (Tidak Hadir)")
            status_opt = input("Pilih status (1-4): ")
            status_map = {'1': 'Hadir', '2': 'Izin', '3': 'Sakit', '4': 'Alfa'}
            status = status_map.get(status_opt, 'Alfa')
            keterangan = input("Keterangan (opsional): ")
            
            if kerja.absensi_kerja_bakti(id_keg, id_warga, status, keterangan):
                print("✓ Absensi berhasil disimpan!")
            else:
                print("✗ Gagal menyimpan absensi.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '4':
            kerja.lihat_kegiatan()
            id_keg = input("\nMasukkan ID Kegiatan untuk lihat absensi: ")
            kerja.lihat_absensi(id_keg)
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '0':
            break

def menu_ronda():
    ronda = RondaModel()
    warga = WargaModel()
    
    while True:
        clear_screen()
        print_header("JADWAL RONDA")
        print("""
┌────────────────────────────────────────────────┐
│  1. Lihat Jadwal Ronda                         │
│  2. Tambah Jadwal Ronda                        │
│  0. Kembali                                    │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-2): ")
        
        if pilihan == '1':
            tanggal = input("Masukkan tanggal (YYYY-MM-DD) atau tekan Enter untuk semua: ")
            ronda.lihat_jadwal(tanggal if tanggal else None)
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '2':
            print("\n📝 TAMBAH JADWAL RONDA")
            print("\n📋 DAFTAR WARGA")
            warga.lihat_semua_warga()
            tanggal = input("\nTanggal (YYYY-MM-DD): ")
            print("\nShift Ronda:")
            print("1. Shift 1 (19-22)")
            print("2. Shift 2 (22-01)")
            print("3. Shift 3 (01-04)")
            print("4. Shift 4 (04-06)")
            shift_opt = input("Pilih shift (1-4): ")
            shift_map = {'1': 'Shift 1 (19-22)', '2': 'Shift 2 (22-01)', '3': 'Shift 3 (01-04)', '4': 'Shift 4 (04-06)'}
            shift = shift_map.get(shift_opt, 'Shift 1 (19-22)')
            w1 = input("ID Petugas 1: ")
            w2 = input("ID Petugas 2: ")
            w3 = input("ID Petugas 3 (opsional, tekan Enter jika tidak ada): ")
            
            data = (tanggal, shift, w1, w2, w3 if w3 else None)
            if ronda.tambah_jadwal(data):
                print("✓ Jadwal ronda berhasil ditambahkan!")
            else:
                print("✗ Gagal menambahkan jadwal.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '0':
            break

def menu_kas():
    kas = KasModel()
    
    while True:
        clear_screen()
        print_header("KAS & IURAN WARGA")
        print("""
┌────────────────────────────────────────────────┐
│  1. Laporan Iuran per Bulan                    │
│  2. Tambah Pembayaran Iuran                    │
│  0. Kembali                                    │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-2): ")
        
        if pilihan == '1':
            bulan = input("Masukkan bulan (contoh: April 2025): ")
            kas.laporan_iuran(bulan)
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '2':
            print("\n📝 TAMBAH PEMBAYARAN IURAN")
            from models_complex import WargaModel
            warga = WargaModel()
            warga.lihat_semua_warga()
            id_warga = input("\nID Warga: ")
            bulan = input("Bulan (contoh: April 2025): ")
            nominal = input("Nominal Iuran: ")
            tgl_bayar = input("Tanggal Bayar (YYYY-MM-DD): ")
            penerima = input("Diterima Oleh: ")
            
            data = (id_warga, bulan, nominal, tgl_bayar, 'Lunas', penerima)
            if kas.tambah_iuran(data):
                print("✓ Pembayaran iuran berhasil dicatat!")
            else:
                print("✗ Gagal mencatat pembayaran.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '0':
            break

def menu_pengumuman():
    from database_complex import Database
    db = Database()
    
    while True:
        clear_screen()
        print_header("PENGUMUMAN")
        print("""
┌────────────────────────────────────────────────┐
│  1. Lihat Pengumuman                           │
│  2. Tambah Pengumuman                          │
│  0. Kembali                                    │
└────────────────────────────────────────────────┘
        """)
        pilihan = input("Pilih menu (0-2): ")
        
        if pilihan == '1':
            query = "SELECT * FROM pengumuman ORDER BY tanggal_dibuat DESC"
            results = db.fetch_all(query)
            if results:
                for r in results:
                    print(f"\n📢 {r['judul']} [{r['prioritas']}]")
                    print(f"   {r['isi']}")
                    print(f"   Berlaku: {r['tanggal_berlaku']} - {r['tanggal_berakhir'] or 'selamanya'}")
                    print("-" * 50)
            else:
                print("Belum ada pengumuman.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '2':
            judul = input("Judul Pengumuman: ")
            isi = input("Isi Pengumuman: ")
            tgl_berlaku = input("Tanggal Berlaku (YYYY-MM-DD): ")
            tgl_berakhir = input("Tanggal Berakhir (YYYY-MM-DD, tekan Enter jika tidak ada): ")
            print("\nPrioritas:")
            print("1. Biasa")
            print("2. Penting")
            print("3. Darurat")
            prioritas_opt = input("Pilih prioritas (1-3): ")
            prioritas_map = {'1': 'Biasa', '2': 'Penting', '3': 'Darurat'}
            prioritas = prioritas_map.get(prioritas_opt, 'Biasa')
            dibuat_oleh = input("ID Pembuat (lihat menu warga): ")
            
            query = """
                INSERT INTO pengumuman (judul, isi, tanggal_berlaku, tanggal_berakhir, prioritas, dibuat_oleh)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            if db.execute_query(query, (judul, isi, tgl_berlaku, tgl_berakhir or None, prioritas, dibuat_oleh)):
                print("✓ Pengumuman berhasil ditambahkan!")
            else:
                print("✗ Gagal menambahkan pengumuman.")
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == '0':
            break

if __name__ == "__main__":
    try:
        menu_utama()
    except KeyboardInterrupt:
        print("\n\nAplikasi dihentikan.")
    except Exception as e:
        print(f"\nTerjadi error: {e}")