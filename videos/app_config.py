# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "בדידה 2"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/discrete-math-2-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]

# same order, names and icons as course.config.json "needHelp". The guided levels are C01.. in every course, so a
# video id is the course letter + the level number: F03 = func_count/C03.
COURSES = [
    ("perm_ie", "תמורות, אי-סדר מלא והכלה והדחה", "🔀"),
    ("func_count", "ספירת פונקציות", "🧮"),
    ("recurrence", "נוסחאות נסיגה", "🔁"),
    ("graphs", "גרפים: עצים, משלים, אוילר והמילטון", "🕸️"),
]
LETTER = {"P": "perm_ie", "F": "func_count", "R": "recurrence", "G": "graphs"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
REF = re.compile(r'"?bankId"?\s*:\s*"([^"]+)"')   # bankId: "…" and JSON-quoted "bankId": "…"
# goal: "…" (with \" escapes) or goal: String.raw`…`
GOAL = re.compile(r'"?goal"?\s*:\s*(?:"((?:[^"\\]|\\.)*)"|String\.raw`([^`]*)`)')


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and re.search(r'"?boss"?\s*:\s*true', f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (L03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = GOAL.search(f.read_text(encoding="utf-8")) if f.exists() else None
    if not m:
        return ""
    if m.group(1) is not None:
        return re.sub(r"\\(.)", r"\1", m.group(1))     # "\\binom" -> "\binom", '\"' -> '"'
    return m.group(2)
