import os
import subprocess
import urllib.request

def download_vlc_installer():
    url = 'https://get.videolan.org/vlc/last/win64/vlc-3.0.11.1-win64.exe'
    local_file = 'vlc_installer.exe'
    print(f"Téléchargement de VLC depuis {url}...")
    urllib.request.urlretrieve(url, local_file)
    print("Téléchargement terminé.")
    return local_file

def install_vlc(installer_path):
    try:
        print(f"Installation de VLC depuis {installer_path}...")
        subprocess.check_call([installer_path, '/S'])
        print("VLC Media Player a été installé avec succès.")
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de l'installation de VLC: {e}")

if __name__ == "__main__":
    installer_path = download_vlc_installer()
    install_vlc(installer_path)
