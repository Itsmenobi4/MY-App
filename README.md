# 🏘️ RT/RW Management System - Smart Village

## 🎯 **Status: COMPLETE** (Desktop GUI + API)

### 🚀 **Quick Start**
```bash
pip install -r requirement.txt
# MySQL: mysql -u root < rt_rw_management.sql
python main_gui_complex.py  # 🎨 MAIN GUI
uvicorn api.main:app --reload  # 🌐 API (localhost:8000/docs)
```

### 📱 **Main GUI** (`main_gui_complex.py`)
Modern Tkinter app (1280x720):
- Dashboard: Charts + Stats real-time
- Full CRUD: Warga/KerjaBakti/Ronda/Iuran/Pengumuman
- Export: Excel/JSON Backup
- Reports: Keuangan bulanan

### 🌐 **REST API** (`api/main.py`)
```
GET /api/warga        # List + search
POST /api/warga       # Create
GET /api/stats        # Dashboard data
GET /api/iuran/{bulan}
POST /api/absensi
```
**Auth:** `Bearer rt_rw_secret_2025`

### 🛠️ **Tech Stack**
```
Backend: MySQL + Python Models
Desktop: Tkinter + Matplotlib
API: FastAPI + Pydantic
Data: Pandas/Excel import
```

### 📂 **Files**
```
├── main_gui_complex.py  # 🎨 USER GUI (MAIN)
├── api/main.py         # 🌐 REST API
├── models_complex.py   # 🗃️ Database Logic
├── rt_rw_management.sql # 🗄️ Schema
└── warga.xlsx          # 📊 Sample Data
```

**Run: `python main_gui_complex.py`** ✨
