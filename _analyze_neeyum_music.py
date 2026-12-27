import csv
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
POOL = ROOT / "segments_must_date_the_play_boy"
MUSIC_DIR = ROOT / "Tamil_shorts_music"
OUT_DIR = ROOT / "EDITED VIDEO" / "mdtp_square_1080x1080"
FPS = 25
WIDTH = HEIGHT = 1080
MIN_SLOW_SPEED = 0.65


TRACKS = [
    {
        "id": "mushroom_social",
        "youtube_id": "S6fNs1J1aRM",
        "title": "Restaurant Style Mushroom Salt & Pepper",
        "output": "Restaurant_Style_Mushroom_Salt_Pepper_1080x1080.mp4",
        "mood": "Bright, sociable, food/restaurant energy; lively opening easing into a warm finish.",
        "analysis": {
            "tempo_bpm": 103.4,
            "rms_by_thirds": [0.316, 0.271, 0.244],
            "onset_strength_by_thirds": [1.876, 1.742, 2.039],
            "interpretation": "The title suggests a playful food short; strong opening loudness and a steady pulse support li