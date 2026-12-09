import yt_dlp

url = "https://www.youtube.com/watch?v=Uj02xNGv-DQ"

ydl_opts = {
    "format": "best",  # beste verfügbare Datei (alternativ z. B. "bestvideo+bestaudio")
    "outtmpl": "%(title)s.%(ext)s",
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])