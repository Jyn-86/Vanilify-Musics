#coding:utf-8
from pytube import YouTube

def verify_link(texte):
    try:
        sound = YouTube(texte)
        a = True
        
    except Exception:
        a = False

    return a