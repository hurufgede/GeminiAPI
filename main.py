from flask import Flask, render_template, request
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    perusahaan = data.get("perusahaan", "Nama Perusahaan")
    periode = data.get("periode", "Periode Tidak Diketahui")
    kategori = data.get("kategori", [])
    keterangan = data.get("keterangan", [])
    jumlah = data.get("jumlah", [])

    transaksi_list = []
    for i in range(len(kategori)):
        if keterangan[i] and jumlah[i]:
            transaksi_list.append(f"{kategori[i]} - {keterangan[i]} : Rp {jumlah[i]}")

    transaksi_str = "\n".join(transaksi_list)

    prompt = f"""
Buat laporan laba rugi dalam HTML tabel berdasarkan data berikut:

Perusahaan: {perusahaan}
Periode: {periode}

Transaksi:
{transaksi_str}

Aturan format:
1. Tampilkan header dengan Nama Perusahaan, judul "Laporan Laba Rugi", Periode, dan catatan "Dalam (Rp)". 
2. Tampilkan tabel dengan kolom "Keterangan" dan "Jumlah (Rp)".
3. Kategorikan transaksi sesuai pendapatan dan Beban.
4. Hitung total pendapatan , total beban, dan laba/rugi bersih (pendapatan - beban).
5. Gunakan format table HTML sederhana (jangan ada <html> dan <body>, hanya konten laporan).
"""
    
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)

    return response.text

if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 8080)))