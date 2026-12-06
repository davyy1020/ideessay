import os
import re
import ssl
import json
import time
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd

WORKSPACE_DIR = r"c:\Users\Davy\Documents\ideessay"
API_URL = "https://riseaward.brida.semarangkota.go.id/api.php"
BASE_URL = "https://riseaward.brida.semarangkota.go.id/"

def sanitize_filename(text, max_len=75):
    if not text:
        return "Untitled"
    # Replace invalid Windows filename characters
    cleaned = re.sub(r'[\\/*?:"<>|\r\n\t]', ' ', str(text))
    # Replace multiple spaces with single space
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip(' .-_')
    return cleaned if cleaned else "Untitled"

def fetch_api_data():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    req = urllib.request.Request(API_URL, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        return json.loads(resp.read().decode('utf-8'))

def download_file(url, target_path, retries=3):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Check if file already exists and is non-empty
    if os.path.exists(target_path) and os.path.getsize(target_path) > 0:
        return True, "Already exists"
    
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
            with urllib.request.urlopen(req, context=ctx, timeout=45) as response:
                content = response.read()
                if len(content) == 0:
                    raise ValueError("Downloaded 0 bytes")
                
                # Write to temp file then rename
                temp_path = target_path + ".tmp"
                with open(temp_path, 'wb') as f:
                    f.write(content)
                os.replace(temp_path, target_path)
                return True, f"Success ({len(content)} bytes)"
        except Exception as e:
            if attempt == retries:
                return False, f"Error after {retries} attempts: {str(e)}"
            time.sleep(1.5)
    return False, "Unknown failure"

def main():
    print("=" * 60)
    print("RISE AWARD DATA DOWNLOADER & ORGANIZER")
    print("=" * 60)
    
    print("\n1. Mengambil data dari API...")
    data = fetch_api_data()
    print(f"   Total data ditemukan: {len(data)} entri.")
    
    # Simpan raw JSON sebagai arsip/backup
    raw_json_path = os.path.join(WORKSPACE_DIR, "data_mentah_api.json")
    with open(raw_json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"   Arsip data mentah disimpan di: {os.path.basename(raw_json_path)}")
    
    # Siapkan list pemrosesan
    processed_records = []
    download_tasks = []
    
    for item in data:
        item_id = str(item.get('id', '')).strip()
        category = str(item.get('category', '')).strip().capitalize()
        sub_theme_label = str(item.get('sub_theme_label') or item.get('sub_theme', 'Lainnya')).strip()
        innovation_title = str(item.get('innovation_title', '')).strip()
        leader_name = str(item.get('leader_name', '')).strip()
        school_name = str(item.get('school_name', '')).strip()
        school_location = str(item.get('school_location', '')).strip()
        leader_major = str(item.get('leader_major', '')).strip()
        leader_email = str(item.get('leader_email', '')).strip()
        leader_phone = str(item.get('leader_phone', '')).strip()
        leader_nik = str(item.get('leader_nik', '')).strip()
        created_at = str(item.get('created_at', '')).strip()
        proposal_file_rel = str(item.get('proposal_file', '')).strip()
        
        # Buat nama folder subtema yang aman
        folder_name = sanitize_filename(sub_theme_label, max_len=60)
        target_folder = os.path.join(WORKSPACE_DIR, folder_name)
        os.makedirs(target_folder, exist_ok=True)
        
        # Buat nama file proposal yang rapi
        # Format: [ID] [Kategori] - [Nama Ketua] - [Judul Inovasi].pdf
        clean_leader = sanitize_filename(leader_name, max_len=30)
        clean_title = sanitize_filename(innovation_title, max_len=60)
        pdf_filename = f"[{item_id}] [{category}] - {clean_leader} - {clean_title}.pdf"
        target_pdf_path = os.path.join(target_folder, pdf_filename)
        
        server_pdf_url = urllib.parse.urljoin(BASE_URL, proposal_file_rel)
        
        record = {
            "ID": item_id,
            "Kategori": category,
            "Subtema": sub_theme_label,
            "Judul Inovasi": innovation_title,
            "Nama Sekolah / Kampus": school_name,
            "Lokasi Sekolah / Kampus": school_location,
            "Nama Ketua": leader_name,
            "Jurusan / Prodi": leader_major,
            "Email Ketua": leader_email,
            "No. HP / WA": leader_phone,
            "NIK Ketua": leader_nik,
            "Waktu Pendaftaran": created_at,
            "Nama File Proposal": pdf_filename,
            "Folder Subtema": folder_name,
            "Link File Server": server_pdf_url
        }
        processed_records.append(record)
        
        download_tasks.append({
            "id": item_id,
            "url": server_pdf_url,
            "target_path": target_pdf_path,
            "title": innovation_title
        })

    print(f"\n2. Membuat file Rekap Excel & CSV...")
    df_all = pd.DataFrame(processed_records)
    
    # 2a. Simpan Rekap Master (Excel dengan Multi-Sheets + CSV)
    master_xlsx = os.path.join(WORKSPACE_DIR, "Rekap_Semua_Data_RISE_Award.xlsx")
    with pd.ExcelWriter(master_xlsx, engine='openpyxl') as writer:
        df_all.to_excel(writer, sheet_name="Semua Data", index=False)
        for subtheme, group_df in df_all.groupby("Subtema"):
            # Max sheet name 31 chars in Excel
            sheet_title = subtheme[:31].replace('/', '-').replace(':', '-')
            group_df.to_excel(writer, sheet_name=sheet_title, index=False)
    
    master_csv = os.path.join(WORKSPACE_DIR, "Rekap_Semua_Data_RISE_Award.csv")
    df_all.to_csv(master_csv, index=False, encoding='utf-8-sig')
    print(f"   Rekap Master Excel: {os.path.basename(master_xlsx)}")
    print(f"   Rekap Master CSV:   {os.path.basename(master_csv)}")

    # 2b. Simpan Rekap per Folder Subtema
    for subtheme, group_df in df_all.groupby("Subtema"):
        folder_name = sanitize_filename(subtheme, max_len=60)
        target_folder = os.path.join(WORKSPACE_DIR, folder_name)
        
        sub_xlsx = os.path.join(target_folder, f"Rekap_{folder_name}.xlsx")
        sub_csv = os.path.join(target_folder, f"Rekap_{folder_name}.csv")
        group_df.to_excel(sub_xlsx, index=False, engine='openpyxl')
        group_df.to_csv(sub_csv, index=False, encoding='utf-8-sig')
        print(f"   -> Subtema [{subtheme}]: {len(group_df)} karya direkap ke folder '{folder_name}'")

    print(f"\n3. Mengunduh {len(download_tasks)} file proposal PDF...")
    success_count = 0
    fail_count = 0
    failed_items = []
    
    # Download dengan 8 threads agar efisien dan stabil
    with ThreadPoolExecutor(max_workers=8) as executor:
        future_to_task = {
            executor.submit(download_file, task["url"], task["target_path"]): task
            for task in download_tasks
        }
        
        total = len(download_tasks)
        done_count = 0
        for future in as_completed(future_to_task):
            task = future_to_task[future]
            done_count += 1
            ok, msg = future.result()
            if ok:
                success_count += 1
            else:
                fail_count += 1
                failed_items.append((task["id"], task["url"], msg))
            
            if done_count % 25 == 0 or done_count == total:
                print(f"   Progress: {done_count}/{total} files (Berhasil: {success_count}, Gagal: {fail_count})")
    
    print("\n" + "=" * 60)
    print("SELESAI!")
    print(f"Total berhasil diunduh : {success_count}/{total}")
    if fail_count > 0:
        print(f"Total gagal diunduh    : {fail_count}")
        for fid, url, err in failed_items:
            print(f"   - ID {fid} ({url}): {err}")
    print("=" * 60)

if __name__ == "__main__":
    main()
