import sqlite3
import json
from datetime import datetime

DB = "research_radar.db"

def connect():
    return sqlite3.connect(DB, check_same_thread=False)

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT, topic TEXT, file_hash TEXT, page_count INTEGER,
            word_count INTEGER, gap_count INTEGER, gaps_json TEXT,
            text_content TEXT, warnings_json TEXT, created_at TEXT
        )""")

def save_analysis(item):
    with connect() as con:
        con.execute("""INSERT INTO analyses
        (filename,topic,file_hash,page_count,word_count,gap_count,gaps_json,text_content,warnings_json,created_at)
        VALUES (?,?,?,?,?,?,?,?,?,?)""", (
            item["filename"], item.get("topic",""), item["file_hash"], item["page_count"],
            item["word_count"], item["gap_count"], json.dumps(item["gaps"]),
            item["text"], json.dumps(item["warnings"]), datetime.now().strftime("%Y-%m-%d %H:%M")
        ))

def load_analyses():
    with connect() as con:
        rows = con.execute("SELECT id,filename,topic,file_hash,page_count,word_count,gap_count,gaps_json,text_content,warnings_json,created_at FROM analyses ORDER BY id DESC").fetchall()
    keys = ["id","filename","topic","file_hash","page_count","word_count","gap_count","gaps","text","warnings","created_at"]
    out = []
    for row in rows:
        d = dict(zip(keys,row))
        d["gaps"] = json.loads(d["gaps"])
        d["warnings"] = json.loads(d["warnings"])
        out.append(d)
    return out
