import random
import string
import requests
from faker import Faker

# Inisialisasi Faker dengan locale Indonesia agar namanya realistis
fake = Faker('id_ID')

def generate_account_data():
    # Generate data random namun realistis
    gender = random.choice(["Laki-laki", "Perempuan"])
    
    # Nama disesuaikan dengan jenis kelamin agar lebih nyata
    if gender == "Laki-laki":
        name = fake.name_male()
    else:
        name = fake.name_female()
        
    # Buat email yang berkaitan dengan nama
    email_name = name.lower().replace(" ", "").replace(".", "").replace(",", "")
    email = f"{email_name}{random.randint(10, 999)}@gmail.com"
    
    # Password acak
    password = fake.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True)
    
    weight = random.randint(40, 120) # dalam kg
    height = random.randint(140, 200) # dalam cm
    
    # 1. Tujuan Utama
    tujuan_utama_list = ["Menurunkan Berat Badan", "Tetap Bugar", "Menjadi Lebih kuat", "Meningkatkan Massa Otot"]
    tujuan_utama = random.choice(tujuan_utama_list)
    
    # 2. Level Aktivitas
    activities = ["Jarang Olahraga", "Aktivitas Ringan", "Aktivitas Sedang", "Aktivitas Berat", "Sangat Aktif"]
    activity = random.choice(activities)
    
    # 3. Jadwal Latihan
    hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    hari = random.choice(hari_list)
    
    program_list = ["Full Body Strength", "Fat Burn Cardio", "HIIT Cardio", "Yoga Flexibility", "ABS Shredder"]
    program = random.choice(program_list)
    
    jam_list = ["06:00", "06:30", "07:00", "07:30", "08:00", "16:00", "16:30", "17:00"]
    jam = random.choice(jam_list)
    
    durasi_list = ["15 Min", "30 Min", "45 Min", "60 Min"]
    durasi = random.choice(durasi_list)
    
    account_data = {
        "email": email,
        "password": password,
        "name": name,
        "gender": gender,
        "weight": weight,
        "height": height,
        "tujuan_utama": tujuan_utama,
        "activity": activity,
        "jadwal_hari": hari,
        "jadwal_program": program,
        "jadwal_jam": jam,
        "jadwal_durasi": durasi
    }
    
    return account_data

def register_to_godiet(data):
    # Ganti 'https://api.godiet.com/register' dengan URL API GoDiet yang sebenarnya
    api_url = "https://api.godiet.com/register" 
    
    try:
        print(f"Mengirim data pendaftaran untuk {data['name']} ke API...")
        # Mengirim data (dalam format JSON) ke API GoDiet
        response = requests.post(api_url, json=data)
        
        if response.status_code in [200, 201]:
            print(f"[SUCCESS] Berhasil mendaftarkan akun: {data['email']}")
            return True
        else:
            print(f"[FAILED] Gagal mendaftar. Status Code: {response.status_code}, Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"[WARNING] Terjadi kesalahan saat menghubungi API: {e}")
        return False

if __name__ == '__main__':
    print("Mulai generate akun untuk GoDiet...\n")
    
    jumlah_akun = 5 # Ubah sesuai kebutuhan
    
    for i in range(jumlah_akun):
        data = generate_account_data()
        print(f"Akun ke-{i+1}:")
        print(f"Nama     : {data['name']}")
        print(f"Email    : {data['email']}")
        print(f"Password : {data['password']}")
        print(f"Kelamin  : {data['gender']}")
        print(f"Berat    : {data['weight']} kg")
        print(f"Tinggi   : {data['height']} cm")
        print(f"Tujuan   : {data['tujuan_utama']}")
        print(f"Aktivitas: {data['activity']}")
        print(f"Jadwal   : Hari {data['jadwal_hari']}, Pukul {data['jadwal_jam']} ({data['jadwal_durasi']})")
        print(f"Program  : {data['jadwal_program']}")
        print("-" * 30)
        
        # Panggil fungsi registrasi ke API
        register_to_godiet(data)
