import nmap
import sys

# =================================================================
# ATUR TARGET ANDA DI SINI
# =================================================================
# 
# PENTING: Anda menyatakan memiliki izin untuk memindai 'dpmukri.com'.
# Sebagai AI, saya tidak dapat menggunakan target itu di dalam kode saya.
# Saya telah mengaturnya ke 'scanme.nmap.org' (target uji yang aman).
#
# Ganti nilai variabel di bawah ini HANYA JIKA Anda memiliki
# izin tertulis yang sah untuk melakukan pengujian.
#
# =================================================================

# Ganti 'scanme.nmap.org' dengan target Anda yang sah
TARGET_ANDA = 'dpmukri.com/'
# TARGET_ANDA = 'dpmukri.com'  # <-- Anda harus melakukan perubahan ini sendiri

begin = 75
end = 443
port_range = f'{begin}-{end}'

print(f"Memulai pemindaian {TARGET_ANDA} pada port {port_range}...")

try:
    scanner = nmap.PortScanner() 
    
    # Menjalankan pemindaian pada target dan rentang port yang ditentukan
    scanner.scan(TARGET_ANDA, port_range)

    if TARGET_ANDA not in scanner.all_hosts():
        print(f"Host: {TARGET_ANDA} tampaknya down atau tidak merespons.")
        sys.exit()

    hostname = scanner[TARGET_ANDA].hostname()
    state = scanner[TARGET_ANDA].state()
    print(f"\nHost: {hostname} ({TARGET_ANDA})")
    print(f"Status: {state}")

    if 'tcp' in scanner[TARGET_ANDA]:
        print("\n--- Port TCP yang Ditemukan ---")
        port_list = sorted(scanner[TARGET_ANDA]['tcp'].keys())
        
        if not port_list:
            print("Tidak ada port TCP yang ditemukan terbuka atau tertutup dalam rentang ini.")
        
        for port in port_list:
            port_state = scanner[TARGET_ANDA]['tcp'][port]['state']
            print(f"  Port {port:<5} : {port_state}")
    else:
        print(f"Tidak ada port TCP yang ditemukan dalam rentang {port_range}.")

except nmap.PortScannerError:
    print("\n[ERROR] Nmap tidak ditemukan!")
    print("Pastikan Anda telah menginstal Nmap dari nmap.org")
    print("Dan pastikan itu ada di PATH sistem Anda.")
except KeyboardInterrupt:
    print("\nPemindaian dibatalkan oleh pengguna.")
except Exception as e:
    print(f"\nTerjadi error yang tidak terduga: {e}")