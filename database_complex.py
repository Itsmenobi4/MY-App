import mysql.connector
from mysql.connector import Error
import json
import os
from datetime import datetime
import pandas as pd

class Database:
    def __init__(self):
        self.connection = None
        self.user = 'root'
        self.password = ''
        self.host = 'localhost'
        self.database = 'rt_rw_management'
        self.connect()
    
    def connect(self):
        try:
            # Tutup koneksi lama jika ada
            if self.connection and self.connection.is_connected():
                self.connection.close()
            
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                autocommit=False,  # Ubah ke False untuk kontrol manual
                use_pure=True,
                consume_results=True  # Tambahkan ini untuk membersihkan hasil yang tidak terbaca
            )
            print("✓ Terhubung ke database")
            return True
        except Error as e:
            print(f"✗ Error: {e}")
            return False
    
    def get_cursor(self):
        if self.connection and self.connection.is_connected():
            try:
                # Buang semua hasil yang belum terbaca
                if self.connection.unread_result:
                    self.connection.get_rows()
            except:
                pass
            return self.connection.cursor(dictionary=True)
        return None
    
    def execute_query(self, query, params=None):
        cursor = None
        try:
            cursor = self.get_cursor()
            if not cursor:
                return None
            
            # Eksekusi query
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Cek apakah query SELECT
            if query.strip().upper().startswith('SELECT'):
                result = cursor.fetchall()
                cursor.close()
                self.connection.commit()
                return result
            else:
                # Untuk INSERT, UPDATE, DELETE
                self.connection.commit()
                affected = cursor.rowcount
                cursor.close()
                return affected
                
        except Error as e:
            print(f"Error query: {e}")
            try:
                if self.connection:
                    self.connection.rollback()
            except:
                pass
            if cursor:
                try:
                    cursor.close()
                except:
                    pass
            return None
    
    def fetch_all(self, query, params=None):
        """Khusus untuk SELECT query"""
        result = self.execute_query(query, params)
        return result if result is not None else []
    
    def fetch_one(self, query, params=None):
        """Khusus untuk SELECT query (1 baris)"""
        result = self.execute_query(query, params)
        return result[0] if result else None
    
    def backup_database(self, backup_path="backup"):
        """Backup database ke file JSON"""
        if not os.path.exists(backup_path):
            os.makedirs(backup_path)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = f"{backup_path}/backup_{timestamp}.json"
        
        tables = ['warga', 'kegiatan_kerja_bakti', 'kehadiran_kerja_bakti', 
                  'jadwal_ronda', 'iuran_kas', 'pengumuman', 'pengurus_rt_rw']
        
        backup_data = {}
        for table in tables:
            data = self.fetch_all(f"SELECT * FROM {table}")
            backup_data[table] = data
        
        with open(backup_file, 'w', encoding='utf-8') as f:
            json.dump(backup_data, f, indent=2, default=str)
        
        return backup_file
    
    def export_to_excel(self, table_name, filename=None):
        """Export tabel ke Excel"""
        if not filename:
            filename = f"export_{table_name}_{datetime.now().strftime('%Y%m%d')}.xlsx"
        
        data = self.fetch_all(f"SELECT * FROM {table_name}")
        if data:
            df = pd.DataFrame(data)
            df.to_excel(filename, index=False)
            return filename
        return None
    
    def get_statistics(self):
        """Mendapatkan statistik lengkap"""
        stats = {}
        
        try:
            # Total warga
            result = self.fetch_one("SELECT COUNT(*) as total FROM warga")
            stats['total_warga'] = result['total'] if result else 0
            
            # Warga per RT
            stats['warga_per_rt'] = self.fetch_all("SELECT rt, COUNT(*) as jumlah FROM warga WHERE rt IS NOT NULL GROUP BY rt")
            
            # Total kegiatan
            result = self.fetch_one("SELECT COUNT(*) as total FROM kegiatan_kerja_bakti")
            stats['total_kegiatan'] = result['total'] if result else 0
            
            # Total iuran terkumpul
            result = self.fetch_one("SELECT SUM(nominal_iuran) as total FROM iuran_kas WHERE status_pembayaran = 'Lunas'")
            stats['total_iuran'] = result['total'] if result and result['total'] else 0
            
            # Iuran per bulan
            stats['iuran_per_bulan'] = self.fetch_all("""
                SELECT bulan, SUM(nominal_iuran) as total 
                FROM iuran_kas 
                WHERE status_pembayaran = 'Lunas' 
                GROUP BY bulan 
                ORDER BY bulan DESC
            """)
            
            # Kehadiran kerja bakti
            stats['rata_kehadiran'] = self.fetch_one("""
                SELECT 
                    COUNT(*) as total_absensi,
                    SUM(CASE WHEN hadir = 'Hadir' THEN 1 ELSE 0 END) as total_hadir,
                    ROUND(CAST(SUM(CASE WHEN hadir = 'Hadir' THEN 100 ELSE 0 END) AS FLOAT) / NULLIF(COUNT(*), 0), 2) as persentase
                FROM kehadiran_kerja_bakti
            """)
            
        except Exception as e:
            print(f"Error getting statistics: {e}")
            stats['total_warga'] = 0
            stats['warga_per_rt'] = []
            stats['total_kegiatan'] = 0
            stats['total_iuran'] = 0
            stats['iuran_per_bulan'] = []
            stats['rata_kehadiran'] = {'total_absensi': 0, 'total_hadir': 0, 'persentase': 0}
        
        return stats
    
    def reset_database(self):
        """Reset database (hapus semua data)"""
        try:
            tables = ['kehadiran_kerja_bakti', 'iuran_kas', 'jadwal_ronda', 
                     'kegiatan_kerja_bakti', 'pengumuman', 'pengurus_rt_rw', 'warga']
            
            for table in tables:
                self.execute_query(f"DELETE FROM {table}")
            
            # Reset auto increment
            for table in tables:
                self.execute_query(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
            
            return True
        except Exception as e:
            print(f"Error reset database: {e}")
            return False
    
    def close(self):
        if self.connection and self.connection.is_connected():
            try:
                # Buang semua hasil yang belum terbaca
                if self.connection.unread_result:
                    self.connection.get_rows()
            except:
                pass
            self.connection.close()
            print("Koneksi database ditutup")