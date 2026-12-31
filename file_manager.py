import json

def dump_JSON_not_raw(filename, data):
    if (filename != "timestamps"):
        filename = "transcripts/" + filename
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(data.to_raw_data(), f, indent=2, ensure_ascii=False)

def dump_JSON(filename, data):
    if (filename != "timestamps"):
        filename = "transcripts/" + filename
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def write_JSON(filename, video_id, keyword, timestamp):
    if (filename != "timestamps"):
        filename = "transcripts/" + filename
    with open(f"{filename}.json", "r") as f:
        existent = json.load(f)
    existent.append({"video": "https://www.youtube.com/watch?v=" + video_id, "keyword": keyword, "timestamp": timestamp})
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(existent, f, indent=2, ensure_ascii=False)

def read_JSON(filename):
    if (filename != "timestamps"):
        filename = "transcripts/" + filename
    with open(f"{filename}.json", "r") as f:
        data = json.load(f)
    return data

def lese_txt(dateipfad: str, zeilennummer: int) -> str:
    with open(dateipfad, "r", encoding="utf-8") as f:
        zeilen = f.readlines()
    
    if (zeilennummer is not None):
        index = zeilennummer - 1
        if 0 <= index < len(zeilen):
            return zeilen[index].rstrip("\n")
    return zeilen