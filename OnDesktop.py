import os
import win32com.client

def create_shortcut(source_path, shortcut_path, icon_path=None, start_in=None):
    shell = win32com.client.Dispatch("WScript.Shell")
    shortcut = shell.CreateShortCut(shortcut_path)
    shortcut.Targetpath = source_path
    if icon_path:
        shortcut.IconLocation = icon_path
    if start_in:
        shortcut.WorkingDirectory = start_in
    shortcut.save()

def main():
    desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
    
    # Chemin complet du fichier .bat
    bat_file = os.path.join(desktop_path, "Vanilify-Musics-main", "Vanilify-Musics-main", "Launcher/launcher.bat")
    
    # Chemin complet du dossier où le raccourci sera créé
    shortcut_folder = desktop_path
    
    # Nom du raccourci
    shortcut_name = "Vanilify Musics.lnk"
    
    # Chemin complet du raccourci
    shortcut_path = os.path.join(shortcut_folder, shortcut_name)
    
    # Chemin complet vers le dossier contenant l'icône
    icon_folder = os.path.join(desktop_path, "Vanilify-Musics-main", "Vanilify-Musics-main", "src")
    
    # Nom de l'icône
    icon_name = "logo1.ico"
    
    # Chemin complet de l'icône
    icon_path = os.path.join(icon_folder, icon_name)
    
    # Chemin complet du dossier de démarrage
    start_in = os.path.join(desktop_path, "Vanilify-Musics-main", "Vanilify-Musics-main")
    
    # Création du raccourci
    create_shortcut(bat_file, shortcut_path, icon_path, start_in)
    
    print("Raccourci créé avec succès !")

if __name__ == "__main__":
    main()
