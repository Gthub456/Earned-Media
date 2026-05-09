from collections import Counter
import re
STOPWORDS = set("a an the and or but if in on of for to from with by as is are was were be been it this that these those into about across after before not no new how why what when where said says can will would should could has have had at its their his her our your they them you we i".split())

def extract_keywords(text: str, top_n: int = 20) -> list[dict]:
    words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9\-]{2,}", text)]
    counts = Counter(w for w in words if w not in STOPWORDS)
    phrases = Counter(" ".join(g) for g in zip(words, words[1:]) if all(x not in STOPWORDS for x in g))
    merged = counts + phrases
    return [{"term": k, "count": v} for k, v in merged.most_common(top_n)]
