import re
import docx2txt
import fitz  
from datetime import datetime
import spacy

try:
    nlp=spacy.load("en_core_web_sm")
except OSError:
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp=spacy.load("en_core_web_sm")


def read_file(filepath):
    if filepath.endswith(".pdf"):
        text=""
        with fitz.open(filepath) as doc:
            for page in doc:
                text+=page.get_text()
        return text
    elif filepath.endswith(".docx"):
        return docx2txt.process(filepath)
    else:
        raise ValueError("Unsupported file format")

def extract_events(filepath):
    text=read_file(filepath)
    doc=nlp(text)

    events=[]
    time_pattern=r"(\d{1,2}:\d{2})"
    date_pattern=r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})"

    for sent in doc.sents:
        matches=re.findall(time_pattern, sent.text)
        if matches:
            events.append({
                "event":sent.text.strip(),
                "start_time":matches[0] if len(matches)>0 else None,
                "end_time":matches[1] if len(matches)>1 else None
            })

    return events
