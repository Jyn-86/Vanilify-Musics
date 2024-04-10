#coding:utf-8
import sqlite3
from Python.dbb_manager import data_base_create

def get_path_from_db(id_music):
    # Vérifier si une base de donnée est existante ou non 
    data_base_create()
    # se connecter à la db 
    connexion = sqlite3.connect('music.db')
    cursor = connexion.cursor()
    # Setup d'une requête SQL 
    locker = "SELECT path FROM Musique WHERE id = ?"
    # Envoie de la requête SQL 
    cursor.execute(locker, (id_music,)) # rajouter une virgule si le programme bug genre (id_music,)
    # Envoyez le résultat 
    result = cursor.fetchone()
    cursor.close()
    # Return de notre valeur "path" si y a un resultat
    return result[0] if result else None

def get_title_from_db(id_music):
    # Vérifier si une base de donnée est existante ou non 
    data_base_create()
    # se connecter à la db 
    connexion = sqlite3.connect('music.db')
    cursor = connexion.cursor()
    # Setup d'une requête SQL 
    locker = "SELECT titre FROM Musique WHERE id = ?"
    # Envoie de la requête SQL 
    cursor.execute(locker, (id_music,))
    # Envoyez le résultat 
    result = cursor.fetchone()
    cursor.close()
    # Return de notre valeur "titre" si y a un resultat
    return result[0] if result else None

