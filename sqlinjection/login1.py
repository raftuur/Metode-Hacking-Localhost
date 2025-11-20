import requests

# Anda perlu menginstal library ini dulu: pip install requests

# 1. Daftar kata (wordlist) bisa dari list atau file .txt
# Di sini kita buat list sederhana saja:
wordlist = ['admin.php', 'login.php', 'test.php', 'info.php', 'bebas.html']

# 2. Minta input URL dari pengguna
base_url = input("Masukkan URL (contoh: http://example.com): ")

# Pastikan URL diakhiri dengan /
if not base_url.endswith('/'):
    base_url += '/'

print(f"[*] Memulai pemindaian di: {base_url}")

# 3. Loop dan Tes
for item in wordlist:
    # Gabungkan URL
    target_url = base_url + item

    try:
        # 4. Buat request
        response = requests.get(target_url, timeout=5)

        # 5. Cek status
        if response.status_code == 200:
            print(f"[+] DITEMUKAN: {target_url} (Status: 200)")
        # Anda juga bisa mengecek status lain, misal 403 (Forbidden)
        # elif response.status_code == 403:
        #     print(f"[!] Terlarang: {target_url} (Status: 403)")

    except requests.exceptions.ConnectionError:
        print(f"[!] Gagal terhubung ke {target_url}")
    except requests.exceptions.Timeout:
        print(f"[!] Timeout saat mencoba {target_url}")

print("[*] Pemindaian selesai.")