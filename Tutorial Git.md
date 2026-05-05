# 🚀 Git Basic Tutorial (Untuk Pemula)

Tutorial ini dibuat untuk kamu yang belum pernah menggunakan Git sama sekali. Kita akan belajar dari nol sampai bisa push ke repository online.

---

## 📦 1. Install Git
Download dan install Git dari:
https://git-scm.com/

Cek instalasi:
git --version

---

## 📁 2. Inisialisasi Repository
Masuk ke folder project:
cd nama-project

Inisialisasi Git:
git init

👉 Ini membuat project kamu menjadi Git repository.

---

## 🔍 3. Cek Status
git status

👉 Digunakan untuk melihat:
- File baru (untracked)
- File yang berubah
- Status staging

---

## ➕ 4. Menambahkan File (git add)

Tambahkan satu file:
git add nama_file

Tambahkan semua file (recommended):
git add .

Alternatif:
git add *

👉 Perbedaan penting:
- git add . → menambahkan semua perubahan (termasuk file di subfolder)
- git add * → bergantung pada shell, bisa tidak mencakup file tersembunyi dan kadang tidak rekursif (kurang disarankan)

👉 File akan masuk ke staging area (siap di-commit).

---

## 💾 5. Commit Perubahan

Commit biasa:
git commit -m "pesan perubahan"

Contoh:
git commit -m "initial commit"

Shortcut:
git commit -am "pesan perubahan"

👉 Perbedaan:
- git commit -m → commit hanya file yang sudah di-add
- git commit -am → otomatis add + commit, **TAPI hanya untuk file yang sudah pernah di-track**
  (file baru tetap harus pakai git add dulu)

---

## 🌐 6. Tambahkan Remote Repository

Contoh menggunakan GitHub:
git remote add origin https://github.com/username/nama-repo.git

Cek remote:
git remote -v

---

## 🚀 7. Push ke Remote

git push -u origin main

👉 Setelah itu cukup pakai:
git push

---

## 🔁 Workflow Harian

Workflow aman (disarankan untuk pemula):
git status
git add .
git commit -m "pesan jelas"
git push

Workflow cepat (kalau sudah paham):
git commit -am "pesan cepat"
git push

---

## ⚠️ Tips Penting

- Jangan asal pakai git add * (bisa miss file)
- Gunakan pesan commit yang jelas
- git commit -am tidak akan include file baru
- Jangan upload file sensitif (password, API key)

---

## 🎯 Contoh Full Workflow

cd project-baru
git init
git add .
git commit -m "initial commit"
git remote add origin https://github.com/username/project-baru.git
git push -u origin main

---

## 📚 Referensi

- Git Official Docs: https://git-scm.com/docs
- GitHub Docs: https://docs.github.com/