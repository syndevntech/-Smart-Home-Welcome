from flask import Flask,request,jsonify
import pygame
import subprocess
import os
import requests
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
print("Token mevcut:", bool(BOT_TOKEN))
print("Chat ID mevcut:", bool(CHAT_ID))
def telegram_message():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data={
        "chat_id":CHAT_ID,
        "text":"Eve Giriş Yapıldı"  
    }   
    response=requests.post(url,json=data,timeout=5)
    print(response.status_code)
    
app=Flask(__name__)
pygame.mixer.init()
def play_music():
    print("Müzik fonksiyonu çalıştı")
    pygame.mixer.music.load("Belisarius-Türkçe çeviri (Latince ile birlikte) Belisarius Turkish translation.mp3")
    pygame.mixer.music.set_volume(1)
    pygame.mixer.music.play()
    print("Müzik fonksiyonu çalıştı")
@app.route("/door",methods=["POST"])
def door_detected():
    data=request.get_data(as_text=True)
    distance=float(data)
    print(f"Mesafe: {distance} cm")
    if distance >0:
        play_music()
        subprocess.Popen(["python3", "interface.py"])
        telegram_message()
    return "Success", 200
app.run(host="0.0.0.0",port=5000)
