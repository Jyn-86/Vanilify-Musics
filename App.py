#coding:utf-8
import vlc
import os
import customtkinter as ctk
from customtkinter import *
from customtkinter import CTkImage, CTkEntry, CTkButton, CTkLabel
from PIL import Image

from Python.audio_manager import get_path_from_db, get_title_from_db
from Python.dbb_manager import show_db_content, data_base_create, delete_row_by_id
from Python.downloader import music_downloader
from Python.verifyLink import verify_link


class MyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.mode = "dark" # set-up color mode 
        ctk.set_appearance_mode(self.mode)  # Modes: system (default), light, dark
        ctk.set_default_color_theme("dark-blue")
        self.statusPlayer = False # Met que le player est sur False 

        # Configuration de VLC (ça m'a fait serrer)
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()

        # Configuration de la fenêtre et quelques variables 
        self.title("Vanilify Music's")
        self.iconbitmap("src/logo1.ico")
        self.geometry("960x540")
        self.minsize(height=690, width=1100)
        self.maxsize(height=690, width=1100)
        self.largeur = 40
        self.hauteur = 5

        # Créer une frame pour le titre "Vanilify Music's"
        self.title_frame = ctk.CTkFrame(self)
        self.title_frame.pack(fill=ctk.X)

        # Afficher le titre centré en haut
        self.label_title = ctk.CTkLabel(self.title_frame, text="Vanilify Music's", font=("Helvetica", 30))
        self.label_title.pack(pady=(10, 5))

        # Créer la frame du "verificator"
        self.verificator_frame = ctk.CTkFrame(self)
        self.verificator_frame.pack(fill=ctk.X)

        # Textbox pour 
        self.my_verificator = ctk.CTkTextbox(self.verificator_frame, height=150, width=500)
        self.my_verificator.pack()

        # Create a frame for buttons "Clear All", "Show Musics", "Select" with their entries and "Download" with its entry
        self.left_frame = ctk.CTkFrame(self)
        self.left_frame.pack(side=ctk.LEFT, fill=ctk.BOTH, expand=True)

        # Create a frame for Player and button player
        self.right_frame = ctk.CTkFrame(self)
        self.right_frame.pack(side=ctk.RIGHT, fill=ctk.BOTH, expand=True)

        # "Widgets" à placer dans le cadre gauche (left_frame)
        self.my_button1 = ctk.CTkButton(self.left_frame, text="Clear All", font=("Helvetica", 10), command=self.clear_button)
        self.my_button1.grid(row=0, column=0, pady=5)

        self.my_button2 = ctk.CTkButton(self.left_frame, text="Show Musics", font=("Helvetica", 10), command=self.show_db_button)
        self.my_button2.grid(row=1, column=0, pady=5)
# Select part
        self.my_button3 = ctk.CTkButton(self.left_frame, text="Select", font=("Helvetica", 10), command=self.selecteur_button)
        self.my_button3.grid(row=2, column=0, pady=5)

        self.my_select_entry = ctk.CTkEntry(self.left_frame, width=30)
        self.my_select_entry.grid(row=2, column=1, pady=5)
# Download part
        self.link_entry = ctk.CTkEntry(self.left_frame, width=150)
        self.link_entry.grid(row=4, column=0, pady=5)

        self.download_button = ctk.CTkButton(self.left_frame, text="Download", command=self.audio_downloader_connector)
        self.download_button.grid(row=5, column=0, pady=5)
# Delete music part
        self.delete_button_ara = ctk.CTkButton(self.left_frame, text="Delete", command=self.delete_button)
        self.delete_button_ara.grid(row=6, column=0, pady=5)
# Light And Dark mode 
        self.my_button_LDM = ctk.CTkButton(self.left_frame, text="Change Light/Dark", command=self.change_mode)
        self.my_button_LDM.grid(row=8, column=0, pady=50)
# Logo part
        # Obtenez le chemin absolu du fichier logo1.png
        absolute_path_logo1 = os.path.abspath("src/logo2.png")
        # Obtenez le chemin absolu du fichier logo2.png
        absolute_path_logo2 = os.path.abspath("src/logo1.png")
        # Créez une instance de CTkImage en utilisant les chemins absolus des images
        self.my_logo = ctk.CTkImage(light_image=Image.open(absolute_path_logo1), dark_image=Image.open(absolute_path_logo2), size=(100, 100))
        self.button_image = ctk.CTkLabel(self.left_frame, image=self.my_logo, text="")
        self.button_image.grid(row=9, column=0, pady=5)
# IMAGEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE        
        # Obtenez le chemin absolu du fichier Lightbackground.png
        absolute_path_LightBack = os.path.abspath("src/Lightbackground.png")
        # Obtenez le chemin absolu du fichier 
        absolute_path_DarkBack = os.path.abspath("src/DarkBackground.jpg")

        # Ouvrir les images
        light_image = Image.open(absolute_path_LightBack)
        dark_image = Image.open(absolute_path_DarkBack)

        # Redimensionner les images pour qu'elles aient les mêmes dimensions
        size = (720, 360)  # Dimensions cibles
        light_image = light_image.resize(size)
        dark_image = dark_image.resize(size)

        # Utiliser les images redimensionnées avec CTkImage
        self.my_background = ctk.CTkImage(light_image=light_image, dark_image=dark_image, size=size)
        ########################[------Lecteur Button------]#####################################
        self.my_button1 = ctk.CTkButton(self.right_frame, text="Stop", font=("Helvetica", 10), command=self.stopmusic)
        self.my_button1.grid(row=1, column=1, pady=5)

        self.my_button2 = ctk.CTkButton(self.right_frame, text="Play", font=("Helvetica", 10), command=self.play_music)
        self.my_button2.grid(row=1, column=2, pady=5)

        self.my_button3 = ctk.CTkButton(self.right_frame, text="Resume", font=("Helvetica", 10), command=self.resumemusic)
        self.my_button3.grid(row=1, column=3, pady=5)

        self.my_button4 = ctk.CTkButton(self.right_frame, text="Pause", font=("Helvetica", 10), command=self.pausemusic)
        self.my_button4.grid(row=1, column=4, pady=5)

        # Ajouter une barre de son pour le lecteur 
        self.volume_scale = ctk.CTkSlider(self.right_frame, from_=0, to=100, command=self.set_volume)
        self.volume_scale.grid(row=1, column=0, pady=10)

        self.label_back = ctk.CTkLabel(self.right_frame, image=self.my_background, text="")
        self.label_back.place(x=20, y=50)

    """
    ███╗░░░███╗███████╗████████╗██╗░░██╗░█████╗░██████╗░███████╗░██████╗
    ████╗░████║██╔════╝╚══██╔══╝██║░░██║██╔══██╗██╔══██╗██╔════╝██╔════╝
    ██╔████╔██║█████╗░░░░░██║░░░███████║██║░░██║██║░░██║█████╗░░╚█████╗░
    ██║╚██╔╝██║██╔══╝░░░░░██║░░░██╔══██║██║░░██║██║░░██║██╔══╝░░░╚═══██╗
    ██║░╚═╝░██║███████╗░░░██║░░░██║░░██║╚█████╔╝██████╔╝███████╗██████╔╝
    ╚═╝░░░░░╚═╝╚══════╝░░░╚═╝░░░╚═╝░░╚═╝░╚════╝░╚═════╝░╚══════╝╚═════╝░
    """

    def change_mode(self):
        # global mode
        if self.mode == "dark":
            ctk.set_appearance_mode("light")
            self.mode = "light"
            ctk.set_default_color_theme("blue")
            # Clear text box
            self.my_verificator.delete("1.0", ctk.END)
            self.my_verificator.insert(END, "Light Mide On...")
        else:
            ctk.set_appearance_mode("dark")
            self.mode = "dark"
            ctk.set_default_color_theme("dark-blue") 
            # Clear text box
            self.my_verificator.delete("1.0", ctk.END)
            self.my_verificator.insert(END, "Dark Mode On...")

    def set_volume(self, volume):
        # Mettre à jour le volume de VLC en fonction de la valeur de la barre de son
        self.player.audio_set_volume(int(volume))

    def clear_button(self):
        self.my_verificator.delete("1.0", ctk.END)
        self.link_entry.delete(0, ctk.END)
        self.my_select_entry.delete(0, ctk.END)

    def show_db_button(self):
        container_music = show_db_content()
        self.my_verificator.delete("1.0", ctk.END) # Effacer le contenu
        self.my_verificator.insert("1.0", container_music)

    def selecteur_button(self):
        id_music_str = self.my_select_entry.get()
        try:
            id_music = int(id_music_str)
            query_retour = get_title_from_db(id_music)
            self.my_verificator.delete("1.0", ctk.END) # Effacer le contenu
            self.my_verificator.insert("1.0", query_retour)
            return id_music
        except ValueError:
            print("La valeur entrée n'est pas un entier valide.")
        except Exception as e:
            e = "Vérifier qu'il y a bien une musique à cet ID."
            self.my_verificator.delete("1.0", ctk.END) # Effacer le contenu
            self.my_verificator.insert("1.0", e)

    def audio_downloader_connector(self):
        data_base_create()
        texte = self.link_entry.get()
        if verify_link(texte):
            self.my_verificator.insert(ctk.END, texte + " a bien été téléchargé !\n")
            self.link_entry.delete(0, ctk.END)
            # Afficher un message de validation et afficher le lien dans l'historique
            music_downloader(texte)
        else:
            error_text = "Le lien que vous venez d'entrer est invalide."
            self.my_verificator.insert(ctk.END, error_text + "\n")
            self.link_entry.delete(0, ctk.END)
            # Afficher un message d'erreur et supprimer le texte de l'Entry
# CHAOS PART 
     
    def delete_button(self): # Va nous permettre d'éffacer une musique de la db et du dossier 
        id_music_str_del = self.my_select_entry.get()
        try:
            id_music_del = int(id_music_str_del)
            query_retour_del = get_path_from_db(id_music_del)
            # Supprimer le fichier audio puis la ligne dans la DB 
            if os.path.exists(query_retour_del): # vérifier si le fichier existe 
                os.remove(query_retour_del) # delete le fichier en question 
                # Maintenant retiré de la DB 
                try:
                    delete_row_by_id(id_music_del) # utilisation de la fonction permettant la requête sql 
                    message_del = f"Le fichier {query_retour_del} à bien été supprimer !"
                    #reindex_table() secret tqt
                    self.my_verificator.delete("1.0", ctk.END) # Effacer le contenu 
                    self.my_verificator.insert("1.0", message_del) # Insertion du message lors de la suppression terminée 
                except Exception as e:
                    print(e)
            else:
                print("Il ne semble pas avoir trouver le fichier en question ? ")
            # Supprimer la ligne de la db 
        except ValueError as e:
            print("La valeur entrée n'est pas un entier valide.", e)
        except Exception as e:
            e = "Erreur lors de la suppressions : Vérifier qu'il y a bien une musique à cet ID."
            self.my_verificator.delete("1.0", ctk.END) # Effacer le contenu
            self.my_verificator.insert("1.0", e)
    """

    ░▒▓███████▓▒░░▒▓█▓▒░       ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓███████▓▒░  
    ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
    ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
    ░▒▓███████▓▒░░▒▓█▓▒░      ░▒▓████████▓▒░░▒▓██████▓▒░░▒▓██████▓▒░ ░▒▓███████▓▒░  
    ░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
    ░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
    ░▒▓█▓▒░      ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░ 

    """


    def stopmusic(self):
        if self.statusPlayer:
            self.player.stop()  # Arrêter la lecture
            #self.player.release()  # Libérer le lecteur média ( sauf que du coup ça kill l'instance VLC )
            self.statusPlayer = False

    def play_music(self):
        if self.statusPlayer == False:
            # Le petit pâté des familles 
            music_id = self.selecteur_button()
            self.musique_actuelle_path = get_path_from_db(music_id)
            self.musique_actuelle_title = get_title_from_db(music_id)
            try:
                self.player = self.instance.media_player_new()  # Créer un nouveau lecteur média
                media = self.instance.media_new(self.musique_actuelle_path)  # Charger le fichier audio
                self.player.set_media(media)  # Attacher le média au lecteur média
                self.player.play()  # Lire le média
                self.my_verificator.delete("1.0", ctk.END) # Effacer le contenue du Player
                self.my_verificator.insert("1.0", f"Now Playing {self.musique_actuelle_title}")
                self.statusPlayer = True
            except Exception as e:
                print(e)

    def resumemusic(self):
        if self.statusPlayer:
            self.player.play()  # Reprendre la lecture

    def pausemusic(self):
        if self.statusPlayer:
            self.player.pause()  # Mettre en pause la lecture

"""
██╗░░░░░░█████╗░██╗░░░██╗███╗░░██╗░█████╗░██╗░░██╗
██║░░░░░██╔══██╗██║░░░██║████╗░██║██╔══██╗██║░░██║
██║░░░░░███████║██║░░░██║██╔██╗██║██║░░╚═╝███████║
██║░░░░░██╔══██║██║░░░██║██║╚████║██║░░██╗██╔══██║
███████╗██║░░██║╚██████╔╝██║░╚███║╚█████╔╝██║░░██║
╚══════╝╚═╝░░╚═╝░╚═════╝░╚═╝░░╚══╝░╚════╝░╚═╝░░╚═╝
"""
if __name__ == "__main__":
    app = MyApp()
    app.mainloop()
