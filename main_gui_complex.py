import tkinter as tk
from tkinter import ttk, messagebox, Toplevel, filedialog, simpledialog
from models_complex import *
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os

class RTRWApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Manajemen RT/RW - Smart Village System")
        self.root.geometry("1280x720")
        self.root.configure(bg='#f5f7fa')
        
        # Warna tema
        self.colors = {
            'primary': '#1abc9c',
            'secondary': '#3498db',
            'danger': '#e74c3c',
            'warning': '#f39c12',
            'dark': '#2c3e50',
            'light': '#ecf0f1',
            'white': '#ffffff',
            'success': '#27ae60',
            'purple': '#9b59b6',
            'sidebar': '#1a252f',
            'bg': '#f5f7fa'
        }
        
        # Inisialisasi model
        self.warga_model = WargaModel()
        self.kerja_model = KerjaBaktiModel()
        self.ronda_model = RondaModel()
        self.kas_model = KasModel()
        self.pengumuman_model = PengumumanModel()
        self.db = self.warga_model.db
        
        self.setup_ui()
        self.setup_styles()
    
    def setup_styles(self):
        """Mengatur style untuk ttk widgets"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("Treeview", 
                       background=self.colors['white'],
                       foreground=self.colors['dark'],
                       rowheight=30,
                       fieldbackground=self.colors['white'],
                       font=('Segoe UI', 10))
        
        style.map('Treeview',
                 background=[('selected', self.colors['primary'])])
        
        style.configure("Treeview.Heading",
                       background=self.colors['primary'],
                       foreground=self.colors['white'],
                       relief='flat',
                       font=('Segoe UI', 11, 'bold'))
        
        style.configure("TCombobox",
                       fieldbackground=self.colors['white'],
                       background=self.colors['white'],
                       font=('Segoe UI', 10))
    
    def create_hover_button(self, parent, text, command, bg_color, hover_color, **kwargs):
        """Membuat tombol dengan efek hover"""
        btn = tk.Button(parent, text=text, command=command,
                       font=('Segoe UI', 11), bg=bg_color, fg='white',
                       bd=0, padx=15, pady=8, cursor='hand2',
                       activebackground=hover_color, activeforeground='white',
                       **kwargs)
        
        def on_enter(e):
            btn['background'] = hover_color
        
        def on_leave(e):
            btn['background'] = bg_color
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        return btn
    
    def setup_ui(self):
        # Frame sidebar
        sidebar = tk.Frame(self.root, bg=self.colors['sidebar'], width=260)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Header sidebar
        header_frame = tk.Frame(sidebar, bg=self.colors['sidebar'], height=120)
        header_frame.pack(fill=tk.X, pady=20)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🏘️ RT/RW", 
                               font=('Segoe UI', 24, 'bold'), 
                               bg=self.colors['sidebar'], fg=self.colors['primary'])
        title_label.pack(pady=(20, 0))
        
        subtitle_label = tk.Label(header_frame, text="Smart Management System", 
                                  font=('Segoe UI', 10), 
                                  bg=self.colors['sidebar'], fg=self.colors['light'])
        subtitle_label.pack()
        
        # Menu utama
        menu_items = [
            ("🏠 Dashboard", self.show_advanced_dashboard),
            ("👥 Data Penduduk", self.show_warga),
            ("🧹 Kerja Bakti", self.show_kerja_bakti),
            ("🌙 Jadwal Ronda", self.show_ronda),
            ("💰 Kas & Iuran", self.show_kas),
            ("📢 Pengumuman", self.show_pengumuman),
        ]
        
        for text, command in menu_items:
            btn_frame = tk.Frame(sidebar, bg=self.colors['sidebar'])
            btn_frame.pack(fill=tk.X, padx=15, pady=3)
            
            btn = tk.Button(btn_frame, text=text, command=command,
                           font=('Segoe UI', 11), bg=self.colors['sidebar'], fg=self.colors['light'],
                           bd=0, padx=15, pady=10, anchor='w', cursor='hand2',
                           activebackground=self.colors['primary'], activeforeground='white')
            btn.pack(fill=tk.X)
            
            def on_enter(e, b=btn):
                b['background'] = self.colors['primary']
                b['fg'] = 'white'
            
            def on_leave(e, b=btn):
                b['background'] = self.colors['sidebar']
                b['fg'] = self.colors['light']
            
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
        
        # Separator
        separator = tk.Frame(sidebar, bg=self.colors['dark'], height=2)
        separator.pack(fill=tk.X, padx=15, pady=10)
        
        # Menu advanced
        advanced_items = [
            ("📤 Export Data", self.show_export_menu),
            ("💾 Backup Database", self.show_backup_menu),
            ("📈 Laporan Keuangan", self.show_laporan_keuangan),
            ("🔄 Reset Database", self.reset_database),
        ]
        
        for text, command in advanced_items:
            btn = tk.Button(sidebar, text=text, command=command,
                           font=('Segoe UI', 10), bg=self.colors['sidebar'], fg=self.colors['light'],
                           bd=0, padx=15, pady=8, anchor='w', cursor='hand2',
                           activebackground=self.colors['purple'], activeforeground='white')
            btn.pack(fill=tk.X, padx=15, pady=3)
        
        # Footer sidebar
        footer_frame = tk.Frame(sidebar, bg=self.colors['sidebar'], height=80)
        footer_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        tk.Label(footer_frame, text="© 2025 RT/RW Management", 
                font=('Segoe UI', 8), bg=self.colors['sidebar'], fg=self.colors['light']).pack(pady=10)
        
        # Frame utama untuk konten
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Tampilkan dashboard awal
        self.show_advanced_dashboard()
    
    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def show_advanced_dashboard(self):
        """Tampilkan dashboard dengan grafik statistik"""
        self.clear_main_frame()
        
        # Header
        header_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=120)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="Dashboard", 
                font=('Segoe UI', 28, 'bold'), bg=self.colors['primary'], fg='white').pack(pady=(35, 0))
        tk.Label(header_frame, text="Selamat Datang di Sistem Manajemen RT/RW Digital", 
                font=('Segoe UI', 12), bg=self.colors['primary'], fg='white').pack()
        
        # Dapatkan statistik
        stats = self.db.get_statistics()
        
        # Card statistik
        cards_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        cards_frame.pack(pady=30, padx=30, fill=tk.X)
        
        cards = [
            ("👥 Total Warga", f"{stats.get('total_warga', 0)}", self.colors['secondary']),
            ("💰 Total Iuran", f"Rp{stats.get('total_iuran', 0):,.0f}", self.colors['success']),
            ("📋 Total Kegiatan", f"{stats.get('total_kegiatan', 0)}", self.colors['purple']),
            ("📊 Kehadiran", f"{stats.get('rata_kehadiran', {}).get('persentase', 0)}%", self.colors['warning']),
        ]
        
        for i, (title, value, color) in enumerate(cards):
            card = tk.Frame(cards_frame, bg='white', relief=tk.RAISED, bd=0, highlightthickness=1, highlightcolor='#e0e0e0')
            card.grid(row=0, column=i, padx=15, pady=10, sticky='nsew')
            cards_frame.grid_columnconfigure(i, weight=1)
            
            color_bar = tk.Frame(card, bg=color, height=5)
            color_bar.pack(fill=tk.X)
            
            tk.Label(card, text=title, font=('Segoe UI', 12), 
                    bg='white', fg='#7f8c8d').pack(pady=(15, 5))
            tk.Label(card, text=value, font=('Segoe UI', 28, 'bold'), 
                    bg='white', fg=color).pack()
            tk.Label(card, text="", font=('Segoe UI', 9), 
                    bg='white').pack(pady=(5, 15))
        
        # Frame untuk grafik
        chart_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        # Grafik
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Bar chart iuran per bulan
        iuran_per_bulan = stats.get('iuran_per_bulan', [])
        if iuran_per_bulan:
            bulan_data = iuran_per_bulan[:6]
            bulan_names = [b['bulan'] for b in bulan_data]
            # b['total'] bisa bertipe decimal.Decimal dari database,
            # sedangkan perhitungan Matplotlib pakai float.
            iuran_values = [float(b['total']) for b in bulan_data]
            
            ax1.bar(bulan_names, iuran_values, color=self.colors['secondary'])
            ax1.set_title('Iuran per Bulan', fontsize=12, fontweight='bold')
            ax1.set_xlabel('Bulan')
            ax1.set_ylabel('Jumlah (Rp)')
            ax1.tick_params(axis='x', rotation=45)
            
            for i, v in enumerate(iuran_values):
                ax1.text(i, v + max(iuran_values) * 0.01, f'Rp{v:,.0f}', ha='center', fontsize=9)
        else:
            ax1.text(0.5, 0.5, 'Belum ada data iuran', ha='center', va='center', transform=ax1.transAxes)
            ax1.set_title('Iuran per Bulan')
        
        # Pie chart warga per RT
        warga_per_rt = stats.get('warga_per_rt', [])
        if warga_per_rt:
            rt_names = [f"RT {r['rt']}" for r in warga_per_rt]
            rt_counts = [r['jumlah'] for r in warga_per_rt]
            colors = [self.colors['secondary'], self.colors['success'], self.colors['purple'], 
                     self.colors['warning'], self.colors['danger']]
            ax2.pie(rt_counts, labels=rt_names, autopct='%1.1f%%', colors=colors[:len(rt_names)])
            ax2.set_title('Distribusi Warga per RT', fontsize=12, fontweight='bold')
        else:
            ax2.text(0.5, 0.5, 'Belum ada data warga', ha='center', va='center', transform=ax2.transAxes)
            ax2.set_title('Distribusi Warga per RT')
        
        plt.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Quick access buttons
        quick_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        quick_frame.pack(pady=20, padx=30, fill=tk.X)
        
        quick_buttons = [
            ("➕ Tambah Warga", self.show_warga, self.colors['success']),
            ("📝 Input Absensi", self.show_kerja_bakti, self.colors['secondary']),
            ("💰 Catat Iuran", self.show_kas, self.colors['warning']),
            ("📢 Buat Pengumuman", self.show_pengumuman, self.colors['purple']),
        ]
        
        for text, command, color in quick_buttons:
            self.create_hover_button(quick_frame, text, command, color, self.colors['dark']).pack(side=tk.LEFT, padx=10)
    
    def show_warga(self):
        self.clear_main_frame()
        
        # Header
        header_frame = tk.Frame(self.main_frame, bg=self.colors['secondary'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📋 Data Penduduk Warga", 
                font=('Segoe UI', 20, 'bold'), bg=self.colors['secondary'], fg='white').pack(pady=20)
        
        # Tombol aksi
        action_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        action_frame.pack(pady=20, padx=30, fill=tk.X)
        
        self.create_hover_button(action_frame, "➕ Tambah Warga", self.tambah_warga_form,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "🔍 Cari Warga", self.cari_warga_dialog,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "📊 Statistik", self.show_statistik_warga,
                                self.colors['purple'], '#8e44ad').pack(side=tk.LEFT, padx=5)
        
        # Frame search
        search_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        search_frame.pack(pady=10, padx=30, fill=tk.X)
        
        tk.Label(search_frame, text="Cari Cepat:", font=('Segoe UI', 11), 
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        
        self.search_entry = tk.Entry(search_frame, width=35, font=('Segoe UI', 11),
                                     relief='solid', bd=1, highlightthickness=0)
        self.search_entry.pack(side=tk.LEFT, padx=10)
        self.search_entry.bind('<Return>', lambda e: self.cari_warga(self.search_entry.get()))
        
        self.create_hover_button(search_frame, "Cari", lambda: self.cari_warga(self.search_entry.get()),
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        # Filter RT
        tk.Label(search_frame, text="Filter RT:", font=('Segoe UI', 11), 
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=(20, 5))
        self.filter_rt_var = tk.StringVar()
        filter_rt_combo = ttk.Combobox(search_frame, textvariable=self.filter_rt_var, 
                                       values=['Semua', '01', '02', '03'], width=10)
        filter_rt_combo.pack(side=tk.LEFT, padx=5)
        filter_rt_combo.set('Semua')
        self.create_hover_button(search_frame, "Filter", self.filter_warga_by_rt,
                                self.colors['warning'], '#e67e22').pack(side=tk.LEFT, padx=5)
        
        # Treeview
        frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        scrollbar_y = tk.Scrollbar(frame)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scrollbar_x = tk.Scrollbar(frame, orient='horizontal')
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.warga_tree = ttk.Treeview(frame, yscrollcommand=scrollbar_y.set, 
                                       xscrollcommand=scrollbar_x.set)
        self.warga_tree['columns'] = ('ID', 'NIK', 'Nama', 'RT', 'RW', 'Telepon', 'Status')
        
        self.warga_tree.column('#0', width=0, stretch=False)
        self.warga_tree.column('ID', width=60, anchor='center')
        self.warga_tree.column('NIK', width=150)
        self.warga_tree.column('Nama', width=220)
        self.warga_tree.column('RT', width=60, anchor='center')
        self.warga_tree.column('RW', width=60, anchor='center')
        self.warga_tree.column('Telepon', width=130)
        self.warga_tree.column('Status', width=100, anchor='center')
        
        self.warga_tree.heading('ID', text='ID')
        self.warga_tree.heading('NIK', text='NIK')
        self.warga_tree.heading('Nama', text='Nama Lengkap')
        self.warga_tree.heading('RT', text='RT')
        self.warga_tree.heading('RW', text='RW')
        self.warga_tree.heading('Telepon', text='Telepon')
        self.warga_tree.heading('Status', text='Status')
        
        self.warga_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar_y.config(command=self.warga_tree.yview)
        scrollbar_x.config(command=self.warga_tree.xview)
        
        # Tombol aksi bawah
        btn_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        btn_frame.pack(pady=15)
        
        self.create_hover_button(btn_frame, "✏️ Edit Warga", self.edit_warga_form,
                                self.colors['warning'], '#e67e22').pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(btn_frame, "🗑 Hapus Terpilih", self.hapus_warga_terpilih,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(btn_frame, "🔄 Refresh", self.load_warga_data,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=10)
        
        self.load_warga_data()
    
    def load_warga_data(self, keyword=None, rt=None):
        for item in self.warga_tree.get_children():
            self.warga_tree.delete(item)
        
        if keyword:
            warga_list = self.warga_model.cari_warga(keyword)
        elif rt and rt != 'Semua':
            warga_list = self.warga_model.lihat_semua_warga(rt=rt)
        else:
            warga_list = self.warga_model.lihat_semua_warga()
        
        for w in warga_list:
            status = "Aktif" if w.get('status_tinggal') == 'Menetap' else "Kontrak"
            self.warga_tree.insert('', 'end', values=(
                w['id_warga'], w['nik'], w['nama_lengkap'], 
                w['rt'] or '-', w['rw'] or '-', w['no_telepon'] or '-', status
            ))
    
    def cari_warga(self, keyword):
        if keyword:
            self.load_warga_data(keyword=keyword)
    
    def filter_warga_by_rt(self):
        rt = self.filter_rt_var.get()
        self.load_warga_data(rt=rt)
    
    def cari_warga_dialog(self):
        keyword = simpledialog.askstring("Cari Warga", "Masukkan nama atau NIK:", parent=self.root)
        if keyword:
            self.cari_warga(keyword)
    
    def tambah_warga_form(self):
        form = Toplevel(self.root)
        form.title("Tambah Warga Baru")
        form.geometry("600x700")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['success'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="➕ Tambah Warga Baru", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['success'], fg='white').pack(pady=15)
        
        fields = [
            ('NIK (16 digit):', 'nik'),
            ('No KK:', 'no_kk'),
            ('Nama Lengkap:', 'nama'),
            ('Tempat Lahir:', 'tempat_lahir'),
            ('Tanggal Lahir (YYYY-MM-DD):', 'tgl_lahir'),
            ('Jenis Kelamin (L/P):', 'jk'),
            ('Alamat:', 'alamat'),
            ('RT:', 'rt'),
            ('RW:', 'rw'),
            ('Status Keluarga:', 'status_keluarga'),
            ('No Telepon:', 'no_telp'),
            ('Pekerjaan:', 'pekerjaan'),
            ('Pendidikan:', 'pendidikan'),
        ]
        
        entries = {}
        
        canvas = tk.Canvas(form, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = tk.Scrollbar(form, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.colors['bg'])
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        for i, (label, key) in enumerate(fields):
            frame = tk.Frame(scrollable_frame, bg=self.colors['bg'])
            frame.pack(fill=tk.X, pady=5)
            
            tk.Label(frame, text=label, width=22, anchor='w', 
                    font=('Segoe UI', 10), bg=self.colors['bg'], fg=self.colors['dark']).pack(side=tk.LEFT)
            entry = tk.Entry(frame, width=35, font=('Segoe UI', 10), 
                            relief='solid', bd=1)
            entry.pack(side=tk.RIGHT, padx=10)
            entries[key] = entry
        
        def save():
            data = (
                entries['nik'].get(),
                entries['no_kk'].get(),
                entries['nama'].get(),
                entries['tempat_lahir'].get(),
                entries['tgl_lahir'].get(),
                entries['jk'].get().upper(),
                entries['alamat'].get(),
                entries['rt'].get(),
                entries['rw'].get(),
                entries['status_keluarga'].get(),
                'Menetap',
                entries['no_telp'].get(),
                entries['pekerjaan'].get(),
                entries['pendidikan'].get(),
            )
            
            success, message = self.warga_model.tambah_warga(data)
            if success:
                messagebox.showinfo("Sukses", message, parent=form)
                form.destroy()
                self.load_warga_data()
            else:
                messagebox.showerror("Error", message, parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def edit_warga_form(self):
        selected = self.warga_tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih warga yang akan diedit!", parent=self.root)
            return
        
        item = self.warga_tree.item(selected[0])
        id_warga = item['values'][0]
        
        # Ambil data warga
        warga = self.warga_model.db.fetch_one("SELECT * FROM warga WHERE id_warga = %s", (id_warga,))
        if not warga:
            return
        
        form = Toplevel(self.root)
        form.title("Edit Warga")
        form.geometry("600x700")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['warning'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="✏️ Edit Warga", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['warning'], fg='white').pack(pady=15)
        
        fields = [
            ('NIK (16 digit):', 'nik', warga['nik']),
            ('No KK:', 'no_kk', warga['no_kk']),
            ('Nama Lengkap:', 'nama', warga['nama_lengkap']),
            ('Tempat Lahir:', 'tempat_lahir', warga['tempat_lahir'] or ''),
            ('Tanggal Lahir (YYYY-MM-DD):', 'tgl_lahir', warga['tanggal_lahir'] or ''),
            ('Jenis Kelamin (L/P):', 'jk', warga['jenis_kelamin']),
            ('Alamat:', 'alamat', warga['alamat'] or ''),
            ('RT:', 'rt', warga['rt'] or ''),
            ('RW:', 'rw', warga['rw'] or ''),
            ('Status Keluarga:', 'status_keluarga', warga['status_hubungan_dalam_keluarga'] or ''),
            ('No Telepon:', 'no_telp', warga['no_telepon'] or ''),
            ('Pekerjaan:', 'pekerjaan', warga['pekerjaan'] or ''),
            ('Pendidikan:', 'pendidikan', warga['pendidikan_terakhir'] or ''),
        ]
        
        entries = {}
        
        canvas = tk.Canvas(form, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = tk.Scrollbar(form, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.colors['bg'])
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        for i, (label, key, default) in enumerate(fields):
            frame = tk.Frame(scrollable_frame, bg=self.colors['bg'])
            frame.pack(fill=tk.X, pady=5)
            
            tk.Label(frame, text=label, width=22, anchor='w', 
                    font=('Segoe UI', 10), bg=self.colors['bg']).pack(side=tk.LEFT)
            entry = tk.Entry(frame, width=35, font=('Segoe UI', 10), 
                            relief='solid', bd=1)
            entry.insert(0, str(default))
            entry.pack(side=tk.RIGHT, padx=10)
            entries[key] = entry
        
        def save():
            data = (
                entries['nik'].get(),
                entries['no_kk'].get(),
                entries['nama'].get(),
                entries['tempat_lahir'].get(),
                entries['tgl_lahir'].get(),
                entries['jk'].get().upper(),
                entries['alamat'].get(),
                entries['rt'].get(),
                entries['rw'].get(),
                entries['status_keluarga'].get(),
                entries['no_telp'].get(),
                entries['pekerjaan'].get(),
                entries['pendidikan'].get(),
            )
            
            if self.warga_model.update_warga(id_warga, data):
                messagebox.showinfo("Sukses", "Warga berhasil diupdate!", parent=form)
                form.destroy()
                self.load_warga_data()
            else:
                messagebox.showerror("Error", "Gagal mengupdate warga", parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Update", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def show_statistik_warga(self):
        stats = self.warga_model.get_statistik_warga()
        
        form = Toplevel(self.root)
        form.title("Statistik Warga")
        form.geometry("500x400")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        
        header_frame = tk.Frame(form, bg=self.colors['purple'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📊 Statistik Warga", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['purple'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        # Total warga
        tk.Label(main_frame, text=f"Total Warga: {stats['total']} orang", 
                font=('Segoe UI', 14, 'bold'), bg=self.colors['bg'], fg=self.colors['dark']).pack(pady=10)
        
        # Warga per RT
        tk.Label(main_frame, text="Distribusi per RT:", font=('Segoe UI', 12, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(20, 5))
        for rt in stats['per_rt']:
            tk.Label(main_frame, text=f"  RT {rt['rt']}: {rt['jumlah']} orang", 
                    font=('Segoe UI', 11), bg=self.colors['bg']).pack(anchor='w')
        
        # Per jenis kelamin
        tk.Label(main_frame, text="Distribusi Jenis Kelamin:", font=('Segoe UI', 12, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(20, 5))
        for jk in stats['per_jk']:
            label = "Laki-laki" if jk['jenis_kelamin'] == 'L' else "Perempuan"
            tk.Label(main_frame, text=f"  {label}: {jk['jumlah']} orang", 
                    font=('Segoe UI', 11), bg=self.colors['bg']).pack(anchor='w')
        
        # Per pendidikan
        tk.Label(main_frame, text="Tingkat Pendidikan:", font=('Segoe UI', 12, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(20, 5))
        for pend in stats['per_pendidikan']:
            if pend['pendidikan_terakhir']:
                tk.Label(main_frame, text=f"  {pend['pendidikan_terakhir']}: {pend['jumlah']} orang", 
                        font=('Segoe UI', 11), bg=self.colors['bg']).pack(anchor='w')
    
    def hapus_warga_terpilih(self):
        selected = self.warga_tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih warga yang akan dihapus!", parent=self.root)
            return
        
        item = self.warga_tree.item(selected[0])
        id_warga = item['values'][0]
        nama = item['values'][2]
        
        if messagebox.askyesno("Konfirmasi", f"Yakin hapus warga '{nama}' (ID {id_warga})?", parent=self.root):
            success, message = self.warga_model.hapus_warga(id_warga)
            if success:
                messagebox.showinfo("Sukses", message, parent=self.root)
                self.load_warga_data()
            else:
                messagebox.showerror("Error", message, parent=self.root)
    
    def show_kerja_bakti(self):
        self.clear_main_frame()
        
        header_frame = tk.Frame(self.main_frame, bg=self.colors['purple'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="🧹 Kegiatan Kerja Bakti", 
                font=('Segoe UI', 20, 'bold'), bg=self.colors['purple'], fg='white').pack(pady=20)
        
        action_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        action_frame.pack(pady=20, padx=30, fill=tk.X)
        
        self.create_hover_button(action_frame, "➕ Tambah Kegiatan", self.tambah_kegiatan_form,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "📝 Input Absensi", self.input_absensi_form,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "📊 Rekap Absensi", self.rekap_absensi_form,
                                self.colors['warning'], '#e67e22').pack(side=tk.LEFT, padx=5)
        
        frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.kegiatan_tree = ttk.Treeview(frame, yscrollcommand=scrollbar.set)
        self.kegiatan_tree['columns'] = ('ID', 'Judul', 'Tanggal', 'Lokasi', 'Penanggung Jawab', 'Target')
        
        self.kegiatan_tree.column('#0', width=0, stretch=False)
        self.kegiatan_tree.column('ID', width=50, anchor='center')
        self.kegiatan_tree.column('Judul', width=250)
        self.kegiatan_tree.column('Tanggal', width=100, anchor='center')
        self.kegiatan_tree.column('Lokasi', width=150)
        self.kegiatan_tree.column('Penanggung Jawab', width=150)
        self.kegiatan_tree.column('Target', width=80, anchor='center')
        
        self.kegiatan_tree.heading('ID', text='ID')
        self.kegiatan_tree.heading('Judul', text='Judul Kegiatan')
        self.kegiatan_tree.heading('Tanggal', text='Tanggal')
        self.kegiatan_tree.heading('Lokasi', text='Lokasi')
        self.kegiatan_tree.heading('Penanggung Jawab', text='Penanggung Jawab')
        self.kegiatan_tree.heading('Target', text='Target')
        
        self.kegiatan_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.kegiatan_tree.yview)
        
        btn_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        btn_frame.pack(pady=15)
        
        self.create_hover_button(btn_frame, "👀 Lihat Absensi", self.lihat_absensi_form,
                                self.colors['purple'], '#8e44ad').pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(btn_frame, "🗑 Hapus Kegiatan", self.hapus_kegiatan,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
        
        self.load_kegiatan_data()
    
    def load_kegiatan_data(self):
        for item in self.kegiatan_tree.get_children():
            self.kegiatan_tree.delete(item)
        
        kegiatan_list = self.kerja_model.lihat_kegiatan()
        for k in kegiatan_list:
            self.kegiatan_tree.insert('', 'end', values=(
                k['id_kegiatan'], k['judul_kegiatan'], k['tanggal'],
                k['lokasi'] or '-', k['penanggung_jawab'] or '-', k['target_peserta'] or '-'
            ))
    
    def hapus_kegiatan(self):
        selected = self.kegiatan_tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih kegiatan yang akan dihapus!")
            return
        
        item = self.kegiatan_tree.item(selected[0])
        id_kegiatan = item['values'][0]
        
        if messagebox.askyesno("Konfirmasi", f"Yakin hapus kegiatan ID {id_kegiatan}?"):
            result = self.kerja_model.db.execute_query("DELETE FROM kegiatan_kerja_bakti WHERE id_kegiatan = %s", (id_kegiatan,))
            if result is not None:
                messagebox.showinfo("Sukses", "Kegiatan berhasil dihapus!")
                self.load_kegiatan_data()
            else:
                messagebox.showerror("Error", "Gagal menghapus kegiatan")
    
    def tambah_kegiatan_form(self):
        form = Toplevel(self.root)
        form.title("Tambah Kegiatan Kerja Bakti")
        form.geometry("600x600")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['success'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="➕ Tambah Kegiatan Kerja Bakti", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['success'], fg='white').pack(pady=15)
        
        fields = [
            ('Judul Kegiatan:', 'judul'),
            ('Deskripsi:', 'deskripsi'),
            ('Tanggal (YYYY-MM-DD):', 'tanggal'),
            ('Waktu Mulai (HH:MM:SS):', 'waktu_mulai'),
            ('Waktu Selesai (HH:MM:SS):', 'waktu_selesai'),
            ('Lokasi:', 'lokasi'),
            ('Penanggung Jawab:', 'pj'),
            ('Target Peserta:', 'target'),
            ('ID Pembuat:', 'created_by'),
        ]
        
        entries = {}
        frame_form = tk.Frame(form, bg=self.colors['bg'])
        frame_form.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        for i, (label, key) in enumerate(fields):
            frame = tk.Frame(frame_form, bg=self.colors['bg'])
            frame.pack(fill=tk.X, pady=5)
            
            tk.Label(frame, text=label, width=20, anchor='w', 
                    font=('Segoe UI', 10), bg=self.colors['bg']).pack(side=tk.LEFT)
            
            if key == 'deskripsi':
                entry = tk.Text(frame, width=40, height=4, font=('Segoe UI', 10), 
                               relief='solid', bd=1)
                entry.pack(side=tk.RIGHT, padx=10)
                entries[key] = entry
            else:
                entry = tk.Entry(frame, width=40, font=('Segoe UI', 10), 
                                relief='solid', bd=1)
                entry.pack(side=tk.RIGHT, padx=10)
                entries[key] = entry
        
        def save():
            deskripsi = entries['deskripsi'].get('1.0', 'end-1c') if 'deskripsi' in entries else ''
            data = (
                entries['judul'].get(),
                deskripsi,
                entries['tanggal'].get(),
                entries['waktu_mulai'].get(),
                entries['waktu_selesai'].get(),
                entries['lokasi'].get(),
                entries['pj'].get(),
                entries['target'].get(),
                entries['created_by'].get(),
            )
            
            success, message = self.kerja_model.tambah_kegiatan(data)
            if success:
                messagebox.showinfo("Sukses", message, parent=form)
                form.destroy()
                self.load_kegiatan_data()
            else:
                messagebox.showerror("Error", message, parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def input_absensi_form(self):
        kegiatan_list = self.kerja_model.lihat_kegiatan()
        if not kegiatan_list:
            messagebox.showwarning("Peringatan", "Belum ada kegiatan kerja bakti!", parent=self.root)
            return
        
        kegiatan_names = [f"{k['id_kegiatan']} - {k['judul_kegiatan']} ({k['tanggal']})" for k in kegiatan_list]
        
        form = Toplevel(self.root)
        form.title("Input Absensi Kerja Bakti")
        form.geometry("600x550")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['secondary'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📝 Input Absensi Kerja Bakti", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['secondary'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="Pilih Kegiatan:", font=('Segoe UI', 11, 'bold'),
                bg=self.colors['bg']).pack(anchor='w')
        kegiatan_combo = ttk.Combobox(main_frame, values=kegiatan_names, width=50, font=('Segoe UI', 10))
        kegiatan_combo.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Pilih Warga:", font=('Segoe UI', 11, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        
        warga_list = self.warga_model.lihat_semua_warga()
        warga_names = [f"{w['id_warga']} - {w['nama_lengkap']} (RT {w['rt']})" for w in warga_list]
        warga_combo = ttk.Combobox(main_frame, values=warga_names, width=50, font=('Segoe UI', 10))
        warga_combo.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Status Kehadiran:", font=('Segoe UI', 11, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        
        status_var = tk.StringVar(value="Hadir")
        status_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        status_frame.pack(pady=5)
        
        status_colors = {'Hadir': self.colors['success'], 'Izin': self.colors['warning'], 
                        'Sakit': self.colors['secondary'], 'Alfa': self.colors['danger']}
        
        for status in ['Hadir', 'Izin', 'Sakit', 'Alfa']:
            rb = tk.Radiobutton(status_frame, text=status, variable=status_var, value=status,
                               bg=self.colors['bg'], fg=status_colors[status],
                               selectcolor=self.colors['bg'], font=('Segoe UI', 10))
            rb.pack(side=tk.LEFT, padx=15)
        
        tk.Label(main_frame, text="Keterangan (opsional):", font=('Segoe UI', 11, 'bold'),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        keterangan_entry = tk.Entry(main_frame, width=50, font=('Segoe UI', 10),
                                    relief='solid', bd=1)
        keterangan_entry.pack(pady=5, fill=tk.X)
        
        def save():
            if not kegiatan_combo.get() or not warga_combo.get():
                messagebox.showwarning("Peringatan", "Pilih kegiatan dan warga terlebih dahulu!", parent=form)
                return
            
            id_kegiatan = kegiatan_combo.get().split(' - ')[0]
            id_warga = warga_combo.get().split(' - ')[0]
            status = status_var.get()
            keterangan = keterangan_entry.get()
            
            if self.kerja_model.absensi_kerja_bakti(id_kegiatan, id_warga, status, keterangan):
                messagebox.showinfo("Sukses", "✓ Absensi berhasil disimpan!", parent=form)
                form.destroy()
            else:
                messagebox.showerror("Error", "✗ Gagal menyimpan absensi", parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan Absensi", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def lihat_absensi_form(self):
        kegiatan_list = self.kerja_model.lihat_kegiatan()
        if not kegiatan_list:
            messagebox.showwarning("Peringatan", "Belum ada kegiatan kerja bakti!", parent=self.root)
            return
        
        kegiatan_names = [f"{k['id_kegiatan']} - {k['judul_kegiatan']} ({k['tanggal']})" for k in kegiatan_list]
        
        form = Toplevel(self.root)
        form.title("Lihat Absensi Kerja Bakti")
        form.geometry("800x500")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        
        header_frame = tk.Frame(form, bg=self.colors['purple'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="👀 Lihat Absensi Kerja Bakti", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['purple'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.X)
        
        tk.Label(main_frame, text="Pilih Kegiatan:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        kegiatan_combo = ttk.Combobox(main_frame, values=kegiatan_names, width=45, font=('Segoe UI', 10))
        kegiatan_combo.pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(main_frame, "Tampilkan", 
                                lambda: self.load_absensi_data(kegiatan_combo, absensi_tree, stats_label),
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=10)
        
        frame = tk.Frame(form, bg=self.colors['bg'])
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        absensi_tree = ttk.Treeview(frame, yscrollcommand=scrollbar.set)
        absensi_tree['columns'] = ('Nama', 'RT', 'Status', 'Keterangan')
        
        absensi_tree.column('#0', width=0, stretch=False)
        absensi_tree.column('Nama', width=200)
        absensi_tree.column('RT', width=60, anchor='center')
        absensi_tree.column('Status', width=100, anchor='center')
        absensi_tree.column('Keterangan', width=350)
        
        absensi_tree.heading('Nama', text='Nama Warga')
        absensi_tree.heading('RT', text='RT')
        absensi_tree.heading('Status', text='Status')
        absensi_tree.heading('Keterangan', text='Keterangan')
        
        absensi_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=absensi_tree.yview)
        
        stats_label = tk.Label(form, text="", bg=self.colors['bg'], font=('Segoe UI', 11, 'bold'),
                              fg=self.colors['primary'])
        stats_label.pack(pady=10)
    
    def rekap_absensi_form(self):
        kegiatan_list = self.kerja_model.lihat_kegiatan()
        if not kegiatan_list:
            messagebox.showwarning("Peringatan", "Belum ada kegiatan kerja bakti!", parent=self.root)
            return
        
        kegiatan_names = [f"{k['id_kegiatan']} - {k['judul_kegiatan']} ({k['tanggal']})" for k in kegiatan_list]
        
        form = Toplevel(self.root)
        form.title("Rekap Absensi")
        form.geometry("600x400")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        
        header_frame = tk.Frame(form, bg=self.colors['warning'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📊 Rekap Absensi Kerja Bakti", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['warning'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.X)
        
        tk.Label(main_frame, text="Pilih Kegiatan:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        kegiatan_combo = ttk.Combobox(main_frame, values=kegiatan_names, width=45, font=('Segoe UI', 10))
        kegiatan_combo.pack(side=tk.LEFT, padx=10)
        
        result_text = tk.Text(form, wrap=tk.WORD, font=('Courier', 10), bg=self.colors['white'])
        result_text.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        def generate_rekap():
            if not kegiatan_combo.get():
                messagebox.showwarning("Peringatan", "Pilih kegiatan terlebih dahulu!")
                return
            
            id_kegiatan = kegiatan_combo.get().split(' - ')[0]
            rekap = self.kerja_model.get_rekap_absensi(id_kegiatan)
            
            result_text.delete(1.0, tk.END)
            
            if rekap:
                result_text.insert(tk.END, "=" * 50 + "\n")
                result_text.insert(tk.END, "REKAP ABSENSI KERJA BAKTI\n")
                result_text.insert(tk.END, "=" * 50 + "\n\n")
                result_text.insert(tk.END, f"Total Peserta: {rekap['total']} orang\n")
                result_text.insert(tk.END, f"✅ Hadir: {rekap['hadir']} orang\n")
                result_text.insert(tk.END, f"📝 Izin: {rekap['izin']} orang\n")
                result_text.insert(tk.END, f"🤒 Sakit: {rekap['sakit']} orang\n")
                result_text.insert(tk.END, f"❌ Alfa: {rekap['alfa']} orang\n")
                result_text.insert(tk.END, f"\n📊 Persentase Kehadiran: {rekap['persentase_kehadiran']}%\n")
            else:
                result_text.insert(tk.END, "Belum ada data absensi untuk kegiatan ini.")
        
        self.create_hover_button(main_frame, "Generate Rekap", generate_rekap,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
    
    def load_absensi_data(self, kegiatan_combo, absensi_tree, stats_label):
        if not kegiatan_combo.get():
            return
        
        id_kegiatan = kegiatan_combo.get().split(' - ')[0]
        absensi_list = self.kerja_model.lihat_absensi(id_kegiatan)
        
        for item in absensi_tree.get_children():
            absensi_tree.delete(item)
        
        for a in absensi_list:
            status = a['hadir']
            if status == 'Hadir':
                status_display = f"✅ {status}"
            elif status == 'Izin':
                status_display = f"📝 {status}"
            elif status == 'Sakit':
                status_display = f"🤒 {status}"
            else:
                status_display = f"❌ {status}"
            
            absensi_tree.insert('', 'end', values=(
                a['nama_lengkap'], a['rt'] or '-', status_display, a['keterangan'] or '-'
            ))
        
        rekap = self.kerja_model.get_rekap_absensi(id_kegiatan)
        if rekap:
            stats_text = f"📊 Total: {rekap['total']}  |  ✅ Hadir: {rekap['hadir']}  |  📝 Izin: {rekap['izin']}  |  🤒 Sakit: {rekap['sakit']}  |  ❌ Alfa: {rekap['alfa']}  |  📈 Kehadiran: {rekap['persentase_kehadiran']}%"
            stats_label.config(text=stats_text)
    
    def show_ronda(self):
        self.clear_main_frame()
        
        header_frame = tk.Frame(self.main_frame, bg=self.colors['warning'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="🌙 Jadwal Ronda Malam", 
                font=('Segoe UI', 20, 'bold'), bg=self.colors['warning'], fg='white').pack(pady=20)
        
        action_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        action_frame.pack(pady=20, padx=30, fill=tk.X)
        
        self.create_hover_button(action_frame, "➕ Tambah Jadwal", self.tambah_jadwal_ronda_form,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "🔄 Refresh", self.load_ronda_data,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.ronda_tree = ttk.Treeview(frame, yscrollcommand=scrollbar.set)
        self.ronda_tree['columns'] = ('ID', 'Tanggal', 'Shift', 'Petugas 1', 'Petugas 2', 'Petugas 3', 'Status')
        
        self.ronda_tree.column('#0', width=0, stretch=False)
        self.ronda_tree.column('ID', width=50, anchor='center')
        self.ronda_tree.column('Tanggal', width=100, anchor='center')
        self.ronda_tree.column('Shift', width=130)
        self.ronda_tree.column('Petugas 1', width=150)
        self.ronda_tree.column('Petugas 2', width=150)
        self.ronda_tree.column('Petugas 3', width=150)
        self.ronda_tree.column('Status', width=100, anchor='center')
        
        self.ronda_tree.heading('ID', text='ID')
        self.ronda_tree.heading('Tanggal', text='Tanggal')
        self.ronda_tree.heading('Shift', text='Shift')
        self.ronda_tree.heading('Petugas 1', text='Petugas 1')
        self.ronda_tree.heading('Petugas 2', text='Petugas 2')
        self.ronda_tree.heading('Petugas 3', text='Petugas 3')
        self.ronda_tree.heading('Status', text='Status')
        
        self.ronda_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.ronda_tree.yview)
        
        self.load_ronda_data()
    
    def load_ronda_data(self):
        for item in self.ronda_tree.get_children():
            self.ronda_tree.delete(item)
        
        ronda_list = self.ronda_model.lihat_jadwal()
        for r in ronda_list:
            status = '✅ Selesai' if r['status_terlaksana'] else '⏳ Menunggu'
            self.ronda_tree.insert('', 'end', values=(
                r['id_jadwal'], r['tanggal'], r['shift'],
                r['petugas1'], r['petugas2'], r['petugas3'], status
            ))
    
    def tambah_jadwal_ronda_form(self):
        form = Toplevel(self.root)
        form.title("Tambah Jadwal Ronda")
        form.geometry("550x550")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['warning'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="➕ Tambah Jadwal Ronda", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['warning'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="Tanggal (YYYY-MM-DD):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w')
        tanggal_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 10),
                                relief='solid', bd=1)
        tanggal_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Shift Ronda:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        shift_var = tk.StringVar(value="Shift 1 (19-22)")
        shift_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        shift_frame.pack(pady=5)
        
        shifts = ['Shift 1 (19-22)', 'Shift 2 (22-01)', 'Shift 3 (01-04)', 'Shift 4 (04-06)']
        for shift in shifts:
            tk.Radiobutton(shift_frame, text=shift, variable=shift_var, value=shift,
                          bg=self.colors['bg'], font=('Segoe UI', 10)).pack(anchor='w')
        
        warga_list = self.warga_model.lihat_semua_warga()
        warga_names = [f"{w['id_warga']} - {w['nama_lengkap']} (RT {w['rt']})" for w in warga_list]
        
        tk.Label(main_frame, text="Petugas 1:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        petugas1_combo = ttk.Combobox(main_frame, values=warga_names, width=45, font=('Segoe UI', 10))
        petugas1_combo.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Petugas 2:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w')
        petugas2_combo = ttk.Combobox(main_frame, values=warga_names, width=45, font=('Segoe UI', 10))
        petugas2_combo.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Petugas 3 (opsional):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w')
        petugas3_combo = ttk.Combobox(main_frame, values=warga_names, width=45, font=('Segoe UI', 10))
        petugas3_combo.pack(pady=5, fill=tk.X)
        
        def save():
            tanggal = tanggal_entry.get()
            shift = shift_var.get()
            
            if not tanggal or not shift:
                messagebox.showwarning("Peringatan", "Tanggal dan shift harus diisi!", parent=form)
                return
            
            if not petugas1_combo.get() or not petugas2_combo.get():
                messagebox.showwarning("Peringatan", "Minimal 2 petugas harus diisi!", parent=form)
                return
            
            id1 = petugas1_combo.get().split(' - ')[0]
            id2 = petugas2_combo.get().split(' - ')[0]
            id3 = petugas3_combo.get().split(' - ')[0] if petugas3_combo.get() else None
            
            data = (tanggal, shift, id1, id2, id3)
            
            success, message = self.ronda_model.tambah_jadwal(data)
            if success:
                messagebox.showinfo("Sukses", message, parent=form)
                form.destroy()
                self.load_ronda_data()
            else:
                messagebox.showerror("Error", message, parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def show_kas(self):
        self.clear_main_frame()
        
        header_frame = tk.Frame(self.main_frame, bg=self.colors['warning'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="💰 Kas & Iuran Warga", 
                font=('Segoe UI', 20, 'bold'), bg=self.colors['warning'], fg='white').pack(pady=20)
        
        action_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        action_frame.pack(pady=20, padx=30, fill=tk.X)
        
        self.create_hover_button(action_frame, "➕ Catat Pembayaran", self.tambah_iuran_form,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=5)
        
        filter_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        filter_frame.pack(pady=10, padx=30, fill=tk.X)
        
        tk.Label(filter_frame, text="Pilih Bulan:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        
        bulan_list = self.kas_model.get_all_bulan()
        bulan_options = [b['bulan'] for b in bulan_list] if bulan_list else ['April 2025']
        self.bulan_var = tk.StringVar(value=bulan_options[0] if bulan_options else '')
        
        bulan_combo = ttk.Combobox(filter_frame, textvariable=self.bulan_var, 
                                   values=bulan_options, width=25, font=('Segoe UI', 10))
        bulan_combo.pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(filter_frame, "Tampilkan", self.load_iuran_data,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.iuran_tree = ttk.Treeview(frame, yscrollcommand=scrollbar.set)
        self.iuran_tree['columns'] = ('Nama', 'RT', 'Nominal', 'Status', 'Tanggal Bayar')
        
        self.iuran_tree.column('#0', width=0, stretch=False)
        self.iuran_tree.column('Nama', width=200)
        self.iuran_tree.column('RT', width=50, anchor='center')
        self.iuran_tree.column('Nominal', width=150, anchor='e')
        self.iuran_tree.column('Status', width=120, anchor='center')
        self.iuran_tree.column('Tanggal Bayar', width=150, anchor='center')
        
        self.iuran_tree.heading('Nama', text='Nama Warga')
        self.iuran_tree.heading('RT', text='RT')
        self.iuran_tree.heading('Nominal', text='Nominal Iuran')
        self.iuran_tree.heading('Status', text='Status')
        self.iuran_tree.heading('Tanggal Bayar', text='Tanggal Bayar')
        
        self.iuran_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.iuran_tree.yview)
        
        self.total_label = tk.Label(self.main_frame, text="", bg=self.colors['bg'], 
                                   font=('Segoe UI', 13, 'bold'), fg=self.colors['success'])
        self.total_label.pack(pady=15)
    
    def load_iuran_data(self):
        bulan = self.bulan_var.get()
        if not bulan:
            return
        
        for item in self.iuran_tree.get_children():
            self.iuran_tree.delete(item)
        
        iuran_list = self.kas_model.laporan_iuran(bulan)
        total = 0
        total_belum = 0
        
        for i in iuran_list:
            status = i['status_pembayaran']
            if status == 'Lunas':
                total += i['nominal_iuran']
                status_display = f"✅ {status}"
            else:
                total_belum += i['nominal_iuran']
                status_display = f"⏳ {status}"
            
            self.iuran_tree.insert('', 'end', values=(
                i['nama_lengkap'], i['rt'] or '-', f"Rp{i['nominal_iuran']:,.0f}", 
                status_display, i['tanggal_bayar'] or '-'
            ))
        
        self.total_label.config(text=f"💰 Total iuran terkumpul: Rp{total:,.0f}  |  ⏳ Belum bayar: Rp{total_belum:,.0f}")
    
    def tambah_iuran_form(self):
        form = Toplevel(self.root)
        form.title("Catat Pembayaran Iuran")
        form.geometry("500x480")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['success'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="💰 Catat Pembayaran Iuran", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['success'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="Pilih Warga:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w')
        warga_list = self.warga_model.lihat_semua_warga()
        warga_names = [f"{w['id_warga']} - {w['nama_lengkap']} (RT {w['rt']})" for w in warga_list]
        warga_combo = ttk.Combobox(main_frame, values=warga_names, width=45, font=('Segoe UI', 10))
        warga_combo.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Bulan (contoh: Mei 2025):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        bulan_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 10),
                              relief='solid', bd=1)
        bulan_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Nominal Iuran:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        nominal_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 10),
                                relief='solid', bd=1)
        nominal_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Tanggal Bayar (YYYY-MM-DD):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        tgl_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 10),
                            relief='solid', bd=1)
        tgl_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Diterima Oleh:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        penerima_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 10),
                                 relief='solid', bd=1)
        penerima_entry.pack(pady=5, fill=tk.X)
        
        def save():
            if not warga_combo.get() or not bulan_entry.get() or not nominal_entry.get():
                messagebox.showwarning("Peringatan", "Semua field harus diisi!", parent=form)
                return
            
            id_warga = warga_combo.get().split(' - ')[0]
            bulan = bulan_entry.get()
            nominal = nominal_entry.get()
            tgl_bayar = tgl_entry.get()
            penerima = penerima_entry.get()
            
            data = (id_warga, bulan, nominal, tgl_bayar, 'Lunas', penerima)
            
            success, message = self.kas_model.tambah_iuran(data)
            if success:
                messagebox.showinfo("Sukses", message, parent=form)
                form.destroy()
                self.load_iuran_data()
            else:
                messagebox.showerror("Error", message, parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def show_pengumuman(self):
        self.clear_main_frame()
        
        header_frame = tk.Frame(self.main_frame, bg=self.colors['primary'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📢 Pengumuman RT/RW", 
                font=('Segoe UI', 20, 'bold'), bg=self.colors['primary'], fg='white').pack(pady=20)
        
        action_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        action_frame.pack(pady=20, padx=30, fill=tk.X)
        
        self.create_hover_button(action_frame, "➕ Tambah Pengumuman", self.tambah_pengumuman_form,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=5)
        
        self.create_hover_button(action_frame, "🔄 Refresh", self.load_pengumuman_data,
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=5)
        
        self.pengumuman_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        self.pengumuman_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        canvas = tk.Canvas(self.pengumuman_frame, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = tk.Scrollbar(self.pengumuman_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=self.colors['bg'])
        
        self.scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        self.load_pengumuman_data()
    
    def load_pengumuman_data(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        pengumuman_list = self.pengumuman_model.lihat_pengumuman()
        
        if not pengumuman_list:
            tk.Label(self.scrollable_frame, text="📭 Belum ada pengumuman.", 
                    font=('Segoe UI', 14), bg=self.colors['bg'], fg='#7f8c8d').pack(pady=50)
            return
        
        for p in pengumuman_list:
            frame = tk.Frame(self.scrollable_frame, bg=self.colors['white'], 
                            relief=tk.RAISED, bd=0, highlightthickness=1, 
                            highlightcolor='#e0e0e0')
            frame.pack(fill=tk.X, padx=10, pady=10)
            
            if p['prioritas'] == 'Darurat':
                color = self.colors['danger']
                icon = "🚨"
            elif p['prioritas'] == 'Penting':
                color = self.colors['warning']
                icon = "⚠️"
            else:
                color = self.colors['primary']
                icon = "📌"
            
            header_frame = tk.Frame(frame, bg=color, height=45)
            header_frame.pack(fill=tk.X)
            header_frame.pack_propagate(False)
            
            tk.Label(header_frame, text=f"{icon} {p['judul']}", font=('Segoe UI', 13, 'bold'),
                    bg=color, fg='white').pack(side=tk.LEFT, padx=15)
            
            priority_badge = tk.Frame(header_frame, bg='white', padx=8, pady=2)
            priority_badge.pack(side=tk.RIGHT, padx=15)
            tk.Label(priority_badge, text=p['prioritas'], font=('Segoe UI', 9, 'bold'),
                    bg='white', fg=color).pack()
            
            content_frame = tk.Frame(frame, bg='white')
            content_frame.pack(fill=tk.X, padx=20, pady=15)
            
            tk.Label(content_frame, text=p['isi'], wraplength=800,
                    justify=tk.LEFT, bg='white', font=('Segoe UI', 11)).pack(anchor='w')
            
            footer_frame = tk.Frame(frame, bg='#f8f9fa', height=35)
            footer_frame.pack(fill=tk.X)
            footer_frame.pack_propagate(False)
            
            tanggal = f"📅 Berlaku: {p['tanggal_berlaku']}"
            if p['tanggal_berakhir']:
                tanggal += f" - {p['tanggal_berakhir']}"
            tk.Label(footer_frame, text=tanggal, font=('Segoe UI', 9),
                    bg='#f8f9fa', fg='#7f8c8d').pack(side=tk.LEFT, padx=15)
            
            tk.Label(footer_frame, text=f"🕐 Dibuat: {p['tanggal_dibuat']}", font=('Segoe UI', 9),
                    bg='#f8f9fa', fg='#7f8c8d').pack(side=tk.RIGHT, padx=15)
    
    def tambah_pengumuman_form(self):
        form = Toplevel(self.root)
        form.title("Tambah Pengumuman")
        form.geometry("600x600")
        form.configure(bg=self.colors['bg'])
        form.transient(self.root)
        form.grab_set()
        
        header_frame = tk.Frame(form, bg=self.colors['primary'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📢 Tambah Pengumuman Baru", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['primary'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(form, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="Judul Pengumuman:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w')
        judul_entry = tk.Entry(main_frame, width=50, font=('Segoe UI', 11),
                              relief='solid', bd=1)
        judul_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Isi Pengumuman:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        isi_text = tk.Text(main_frame, width=50, height=6, font=('Segoe UI', 11),
                          relief='solid', bd=1)
        isi_text.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Tanggal Berlaku (YYYY-MM-DD):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        tgl_berlaku_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 11),
                                    relief='solid', bd=1)
        tgl_berlaku_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Tanggal Berakhir (YYYY-MM-DD) - kosongkan jika tidak ada:", 
                font=('Segoe UI', 10), bg=self.colors['bg'], fg='#7f8c8d').pack(anchor='w')
        tgl_berakhir_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 11),
                                     relief='solid', bd=1)
        tgl_berakhir_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Prioritas:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        prioritas_var = tk.StringVar(value="Biasa")
        prioritas_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        prioritas_frame.pack(pady=5)
        
        for prioritas in ['Biasa', 'Penting', 'Darurat']:
            rb = tk.Radiobutton(prioritas_frame, text=prioritas, variable=prioritas_var, 
                               value=prioritas, bg=self.colors['bg'], font=('Segoe UI', 10))
            rb.pack(side=tk.LEFT, padx=15)
        
        tk.Label(main_frame, text="ID Pembuat (lihat menu warga):", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(anchor='w', pady=(15,0))
        dibuat_oleh_entry = tk.Entry(main_frame, width=30, font=('Segoe UI', 11),
                                    relief='solid', bd=1)
        dibuat_oleh_entry.pack(pady=5, fill=tk.X)
        
        def save():
            judul = judul_entry.get()
            isi = isi_text.get('1.0', 'end-1c')
            tgl_berlaku = tgl_berlaku_entry.get()
            tgl_berakhir = tgl_berakhir_entry.get() or None
            prioritas = prioritas_var.get()
            dibuat_oleh = dibuat_oleh_entry.get()
            
            if not judul or not isi or not tgl_berlaku or not dibuat_oleh:
                messagebox.showwarning("Peringatan", "Field yang bertanda * harus diisi!", parent=form)
                return
            
            data = (judul, isi, tgl_berlaku, tgl_berakhir, prioritas, dibuat_oleh)
            
            success, message = self.pengumuman_model.tambah_pengumuman(data)
            if success:
                messagebox.showinfo("Sukses", message, parent=form)
                form.destroy()
                self.load_pengumuman_data()
            else:
                messagebox.showerror("Error", message, parent=form)
        
        btn_frame = tk.Frame(form, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Simpan", save, 
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        self.create_hover_button(btn_frame, "Batal", form.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def show_export_menu(self):
        """Menu export data ke Excel"""
        export_window = Toplevel(self.root)
        export_window.title("Export Data")
        export_window.geometry("400x350")
        export_window.configure(bg=self.colors['bg'])
        export_window.transient(self.root)
        
        header_frame = tk.Frame(export_window, bg=self.colors['secondary'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📤 Export Data", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['secondary'], fg='white').pack(pady=15)
        
        main_frame = tk.Frame(export_window, bg=self.colors['bg'])
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        tables = [
            ('warga', 'Data Penduduk'),
            ('kegiatan_kerja_bakti', 'Kegiatan Kerja Bakti'),
            ('jadwal_ronda', 'Jadwal Ronda'),
            ('iuran_kas', 'Iuran Kas'),
            ('pengumuman', 'Pengumuman')
        ]
        
        for table, label in tables:
            btn = self.create_hover_button(main_frame, f"📊 Export {label}", 
                                          lambda t=table: self.export_table(t),
                                          self.colors['primary'], self.colors['secondary'])
            btn.pack(fill=tk.X, pady=5)
    
    def export_table(self, table_name):
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=f"{table_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        )
        if filename:
            result = self.db.export_to_excel(table_name, filename)
            if result:
                messagebox.showinfo("Sukses", f"Data {table_name} berhasil diexport ke\n{filename}")
            else:
                messagebox.showerror("Error", f"Gagal export data {table_name}")
    
    def show_backup_menu(self):
        """Backup database"""
        backup_dir = filedialog.askdirectory(title="Pilih folder untuk menyimpan backup")
        if backup_dir:
            backup_file = self.db.backup_database(backup_dir)
            if backup_file:
                messagebox.showinfo("Sukses", f"Backup database berhasil disimpan di:\n{backup_file}")
            else:
                messagebox.showerror("Error", "Gagal melakukan backup database!")
    
    def show_laporan_keuangan(self):
        """Laporan keuangan detail"""
        report_window = Toplevel(self.root)
        report_window.title("Laporan Keuangan Detail")
        report_window.geometry("800x600")
        report_window.configure(bg=self.colors['bg'])
        report_window.transient(self.root)
        
        header_frame = tk.Frame(report_window, bg=self.colors['success'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="📈 Laporan Keuangan", 
                font=('Segoe UI', 16, 'bold'), bg=self.colors['success'], fg='white').pack(pady=15)
        
        filter_frame = tk.Frame(report_window, bg=self.colors['bg'])
        filter_frame.pack(pady=20, padx=30, fill=tk.X)
        
        tk.Label(filter_frame, text="Pilih Bulan:", font=('Segoe UI', 11),
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=5)
        
        bulan_list = self.kas_model.get_all_bulan()
        bulan_options = [b['bulan'] for b in bulan_list] if bulan_list else []
        bulan_var = tk.StringVar()
        bulan_combo = ttk.Combobox(filter_frame, textvariable=bulan_var, values=bulan_options, width=25)
        bulan_combo.pack(side=tk.LEFT, padx=10)
        
        text_frame = tk.Frame(report_window, bg=self.colors['bg'])
        text_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        text_widget = tk.Text(text_frame, wrap=tk.WORD, font=('Courier', 10), bg=self.colors['white'])
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(text_widget)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=text_widget.yview)
        
        def generate_report():
            bulan = bulan_var.get()
            if not bulan:
                messagebox.showwarning("Peringatan", "Pilih bulan terlebih dahulu!", parent=report_window)
                return
            
            report = self.kas_model.get_laporan_keuangan(bulan)
            iuran_list = self.kas_model.laporan_iuran(bulan)
            
            text_widget.delete(1.0, tk.END)
            
            text_widget.insert(tk.END, "=" * 70 + "\n")
            text_widget.insert(tk.END, f"LAPORAN KEUANGAN RT/RW\n")
            text_widget.insert(tk.END, f"Periode: {bulan}\n")
            text_widget.insert(tk.END, f"Tanggal: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
            text_widget.insert(tk.END, "=" * 70 + "\n\n")
            
            text_widget.insert(tk.END, "RINGKASAN KEUANGAN\n")
            text_widget.insert(tk.END, "-" * 40 + "\n")
            text_widget.insert(tk.END, f"Total Warga: {report['total_warga']} KK\n")
            text_widget.insert(tk.END, f"Sudah Bayar: {report['sudah_bayar']} KK\n")
            text_widget.insert(tk.END, f"Belum Bayar: {report['belum_bayar']} KK\n")
            text_widget.insert(tk.END, f"Persentase Kehadiran: {report['persentase']}%\n")
            text_widget.insert(tk.END, f"Total Pemasukan: Rp{report['pemasukan']:,.0f}\n\n")
            
            text_widget.insert(tk.END, "DETAIL PEMBAYARAN PER WARGA\n")
            text_widget.insert(tk.END, "-" * 70 + "\n")
            text_widget.insert(tk.END, f"{'No':<4} {'Nama Warga':<30} {'RT':<5} {'Status':<12} {'Nominal':>15}\n")
            text_widget.insert(tk.END, "-" * 70 + "\n")
            
            for i, iuran in enumerate(iuran_list, 1):
                status = "✓ LUNAS" if iuran['status_pembayaran'] == 'Lunas' else "⏳ BELUM"
                nominal = f"Rp{iuran['nominal_iuran']:,.0f}"
                text_widget.insert(tk.END, f"{i:<4} {iuran['nama_lengkap']:<30} {iuran['rt']:<5} {status:<12} {nominal:>15}\n")
            
            text_widget.insert(tk.END, "\n" + "=" * 70 + "\n")
            text_widget.insert(tk.END, f"TOTAL TERKUMPUL: Rp{report['pemasukan']:,.0f}\n")
            text_widget.insert(tk.END, "=" * 70 + "\n")
        
        btn_frame = tk.Frame(report_window, bg=self.colors['bg'])
        btn_frame.pack(pady=20)
        
        self.create_hover_button(btn_frame, "Generate Laporan", generate_report,
                                self.colors['success'], '#219a52').pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(btn_frame, "Cetak", lambda: self.print_report(text_widget),
                                self.colors['secondary'], '#2980b9').pack(side=tk.LEFT, padx=10)
        
        self.create_hover_button(btn_frame, "Tutup", report_window.destroy,
                                self.colors['danger'], '#c0392b').pack(side=tk.LEFT, padx=10)
    
    def print_report(self, text_widget):
        """Print atau save report sebagai file teks"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"laporan_keuangan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        if filename:
            content = text_widget.get(1.0, tk.END)
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            messagebox.showinfo("Sukses", f"Laporan berhasil disimpan ke\n{filename}")
    
    def reset_database(self):
        """Reset database (hapus semua data)"""
        if messagebox.askyesno("Peringatan", "RESET DATABASE akan menghapus SEMUA data!\n\nApakah Anda yakin?", parent=self.root):
            if messagebox.askyesno("Konfirmasi", "Ketik 'RESET' untuk konfirmasi:", parent=self.root):
                tables = ['kehadiran_kerja_bakti', 'iuran_kas', 'jadwal_ronda', 
                         'kegiatan_kerja_bakti', 'pengumuman', 'pengurus_rt_rw', 'warga']
                
                for table in tables:
                    self.db.execute_query(f"DELETE FROM {table}")
                    self.db.execute_query(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
                
                messagebox.showinfo("Sukses", "Database berhasil direset!")
                self.show_advanced_dashboard()

if __name__ == "__main__":
    root = tk.Tk()
    app = RTRWApp(root)
    root.mainloop()