#coding:utf-8
from pytube import YouTube
from datetime import datetime
import sqlite3
import os 
import os.path
import sys

console_command = 'cls' # A changer si besoin 

def music_downloader(url):
    maintenant = datetime.now()

    date = maintenant.strftime("%H:%M %d %B %Y")
    # Variable locale yt créer 
    yt = YouTube(url)

    # Extraction du fichier audio de la vidéo
    audio_stream = yt.streams.filter(only_audio=True).first()

    # Demander la destination du fichier 
    destination = './music'

    # Télécharger le fichier audio
    out_file = audio_stream.download(destination)

    # Sauvegarder le fichier
    base, ext = os.path.splitext(out_file)
    new_file = base + ".wav"
    destination_musique = os.path.realpath(new_file)

    # Enlever les espaces dans le titre de musiques
    video_title = yt.title

    if os.path.exists(new_file) == True:
        print("Cette musique est déjà présente dans votre appareil ! ")
        a = "Cette musique est déjà présente dans votre appareil ! " # Si la musique existe déjà dans ce cas une erreur est renvoyée
        file_to_delete = base + ".mp4"
        if os.path.isfile(file_to_delete):
            os.remove(file_to_delete)
            os.system(console_command)
            
    else:
    # Renommer le fichier de la vidéo par le nouveau sans espace
        os.rename(out_file, new_file)

    # Afficher le résultat 
    print(yt.title + "Téléchager avec succès !") 

    try: 
        # Récupéré l'information si le sons à bien été ajouté à la base de donnée 

        # Ajouter les informations à la base de données
        db = sqlite3.connect("music.db")
        db_cursor = db.cursor()
        db_cursor.execute("INSERT INTO Musique (titre, date_ajout, path) VALUES (?,?,?)", (video_title, date, destination_musique))
        # Sauvegarder les modifications
        db.commit()
        # Fermer la connexion à la base de donnée 
        db.close()

    except sqlite3.Error as e:
        a = f"Erreur = > {e}" # Renvoie l'erreur de la DB 


    