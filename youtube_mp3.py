import subprocess
import sys
import os

# Installer yt-dlp automatiquement si absent
try:
    import yt_dlp
except ImportError:
    print("Installation de yt-dlp...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp", "-q"])
    import yt_dlp

# Dossier Téléchargements (fonctionne sur Windows, Mac et Linux)
folder = os.path.join(os.path.expanduser("~"), "Téléchargements")
if not os.path.exists(folder):
    folder = os.path.join(os.path.expanduser("~"), "Downloads")  # fallback anglais
os.makedirs(folder, exist_ok=True)

lien = input("Colle le lien YouTube ici : ").strip()

options = {
    "format": "bestaudio/best",
    "outtmpl": os.path.join(folder, "%(title)s.%(ext)s"),
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
    "quiet": False,
    "no_warnings": False,
}

print(f"\nTéléchargement en cours...\nDestination : {folder}\n")

with yt_dlp.YoutubeDL(options) as ydl:
    ydl.download([lien])

print("\nTéléchargement terminé !")