import requests


def ambil_user(username):
    url = "https://api.github.com/users/" + username
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None

def tampilkan_profil(data):
    print("=== Profil GitHub ===")
    print("Username    :", data["login"])
    print("Nama        :", data["name"])
    print("Repo publik :", data["public_repos"])
    print("Followers   :", data["followers"])
    print("Following   :", data["following"])
    print("Akun dibuat :", data["created_at"])


username = input("Masukkan username GitHub: ")
data = ambil_user(username)

if data is None:
    print("User tidak ditemukan.")
else:
    tampilkan_profil(data)