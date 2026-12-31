def keyword_search(data, keywords):
    timestamps = []

    for subset in data:
        text = subset["text"]
        start = subset["start"]
        duration = subset["duration"]
        for keyword in keywords:
            if (search_subset(text, keyword)):
                h, m, s = sekunden_in_hms(start)
                timestamps.append(h+":"+m+":"+s)
                timestamps.append(keyword)
    return timestamps

def search_subset(text, keyword):
    if text:
        subset_chars = text.split()
        for i in range (len(subset_chars)):
            if (keyword in subset_chars[i].lower()):
                return True
    return False

def sekunden_in_hms(sekunden: int) -> tuple[str, str, str]:
    minuten, rest_sekunden = divmod(sekunden, 60)
    stunden, rest_minuten = divmod(minuten, 60)
    return f"{int(stunden):02d}", f"{int(rest_minuten):02d}", f"{int(rest_sekunden):02d}"