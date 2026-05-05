from database_complex import Database

db = Database()
results = db.fetch_all("SELECT * FROM warga")
print(f"Jumlah data: {len(results)}")
for row in results:
    print(row)
db.close()
