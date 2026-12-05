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


def ambil_repo(username):
    url = "https://api.github.com/users/" + username + "/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


username = input("Masukkan username GitHub: ")
data = ambil_user(username)

if data is None:
    print("User tidak ditemukan.")
else:
    tampilkan_profil(data)

    repos = ambil_repo(username)
    print("\n=== 5 Repository Pertama ===")
    if repos is None:
        print("Gagal mengambil daftar repository.")
    else:
        for repo in repos[:5]:
            print("-", repo["name"], "|", repo["language"])