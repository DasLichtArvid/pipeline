from yt_stats import YTstats
from transcript import transcript
import string

def lese_zeile(dateipfad: str, zeilennummer: int) -> str:
    with open(dateipfad, "r", encoding="utf-8") as f:
        zeilen = f.readlines()
    
    index = zeilennummer - 1
    if 0 <= index < len(zeilen):
        return zeilen[index].rstrip("\n")
    return None

def findVideos():
    API_KEY = lese_zeile("keys.txt", 2)
    yt = YTstats(API_KEY, 1)
    IDs = yt.get_IDs_by_query("python",3)
    yt._get_single_video_data(IDs[0], "contentDetails")
    yt.dump_video_IDs("test")  # dumps to .json

def transcripting():
    tra = transcript(None)
    tra.full("Praesentation englisch.mov")

if __name__ == "__main__":
    #findVideos()
    transcripting()
