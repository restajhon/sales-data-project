import pandas as pd

# ── 1. LOAD DATA ──────────────────────────────────────────────
df = pd.read_excel("data/raw/report_data_quality.xlsx", sheet_name="Raw Data")

print("✅ Data loaded!")
print(f"   Shape awal: {df.shape[0]} baris, {df.shape[1]} kolom\n")

# ── 2. HAPUS KOLOM INDEX BAWAAN ───────────────────────────────
if "Index" in df.columns:
    df = df.drop(columns=["Index"])
    print("✅ Kolom 'Index' dihapus")

# ── 3. HAPUS DUPLIKAT ─────────────────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"✅ Duplikat dihapus: {before - len(df)} baris")

# ── 4. HAPUS BARIS DENGAN CUSTOMERID KOSONG ───────────────────
before = len(df)
df = df.dropna(subset=["CustomerID"])
print(f"✅ Baris tanpa CustomerID dihapus: {before - len(df)} baris")

# ── 5. BERSIHKAN UNITPRICE (koma → titik, jadikan float) ──────
df["UnitPrice"] = (
    df["UnitPrice"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .astype(float)
)
print("✅ UnitPrice dikonversi ke format desimal")

# ── 6. STANDARISASI INVOICEDATE ───────────────────────────────
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], dayfirst=True, errors="coerce")
df["Date"] = df["InvoiceDate"].dt.date
df["Time"] = df["InvoiceDate"].dt.time
df = df.drop(columns=["InvoiceDate"])
print("✅ InvoiceDate dipisah jadi kolom 'Date' dan 'Time'")

# ── 7. BERSIHKAN KOLOM STATUS ─────────────────────────────────
df["Status"] = df["Status"].str.strip().str.title()
print("✅ Kolom Status distandarisasi")

# ── 8. HAPUS QUANTITY & UNITPRICE YANG NEGATIF ────────────────
before = len(df)
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
print(f"✅ Baris Quantity/UnitPrice negatif dihapus: {before - len(df)} baris")

# ── 9. TAMBAH KOLOM TOTAL SALES ───────────────────────────────
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]
df["TotalSales"] = df["TotalSales"].round(2)
print("✅ Kolom 'TotalSales' ditambahkan")

# ── 10. RESET INDEX & SIMPAN ──────────────────────────────────
df = df.reset_index(drop=True)

output_path = "data/clean/sales_data_clean.xlsx"
df.to_excel(output_path, index=False, sheet_name="Clean Data")

print(f"\n🎉 Selesai! File tersimpan di: {output_path}")
print(f"   Shape akhir: {df.shape[0]} baris, {df.shape[1]} kolom")
print(f"\nPreview:\n{df.head(5)}")
