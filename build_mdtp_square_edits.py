import csv
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
POOL = ROOT / "segments_must_date_the_playboy"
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
            "interpretation": "The title suggests a playful food short; strong opening loudness and a steady pulse support lively social/table moments, then a warmer close.",
        },
        "shots": [
            ("C007", 2.4, "Woman in blue makes an expressive, playful gesture in a bright room.", 9.0, "A light, animated opener matches the track's upbeat start."),
            ("C005", 2.0, "Young man in white smiles in a bright room.", 9.2, "A clear positive reaction; avoids a melancholy opening."),
            ("C012", 2.0, "Woman turns a small, shy smile toward the man.", 9.2, "A matching response keeps the interaction warm."),
            ("C023", 2.0, "Young man looks up with an open, playful expression.", 8.9, "A quick reaction shot adds movement."),
            ("C014", 2.0, "The couple share a quiet, amused look in a bright hallway.", 8.8, "Closes the light meet-cute beat before moving settings."),
            ("C026", 2.0, "Couple lean together by an airplane window in a warm, intimate moment.", 8.6, "A brief affectionate beat connects the playful opening to the social sequence."),
            ("seg_0180", 1.5, "Man opens his arms in an animated, welcoming gesture.", 8.7, "A readable gesture works as a quick musical accent."),
            ("seg_0261", 5.5, "Bright restaurant/cafe group interaction with people moving through the space.", 9.1, "The closest visual match to the food/restaurant theme; gives the music room to breathe."),
            ("ep4_0013", 3.5, "Couple at a nightclub bar table, talking with animated expressions.", 8.7, "Moves into a dining-table setting with social energy."),
            ("ep4_0028", 2.0, "Woman touches her hair while a seated man pours a drink at the table.", 8.6, "The drink-pour and table action directly support the restaurant cue."),
            ("ep4_0031", 2.8, "Small group at a club table sharing drinks.", 8.4, "Adds a wider social view rather than another close-up."),
            ("ep4_0032", 2.5, "Woman smiles while the man listens.", 9.1, "A genuinely warm expression keeps the upbeat mood explicit."),
            ("ep4_0027", 6.7, "Young man at a booth sipping a drink with a relaxed look.", 8.1, "A relaxed late-song hold follows the track's declining overall loudness."),
            ("ep4_0039", 4.0, "Group at a table; one man drinks while the woman watches.", 7.9, "A brief social-table beat bridges into the final intimate moment."),
            ("ep4_0058", None, "Couple hold hands and she leans against his shoulder.", 8.8, "A warm, affectionate ending resolves the social montage without a sad image."),
        ],
    },
    {
        "id": "azhagai_romance",
        "youtube_id": "lQvn6gWY74o",
        "title": "Azhagai Neeti Aalai Izhuthai",
        "output": "Azhagai_Neeti_Aalai_Izhuthai_1080x1080.mp4",
        "mood": "Positive romantic lift; build from curiosity and smiles toward mutual affection.",
        "analysis": {
            "tempo_bpm": 143.6,
            "rms_by_thirds": [0.171, 0.255, 0.293],
            "spectral_centroid_by_thirds_hz": [2456.3, 2242.3, 2023.6],
            "interpretation": "The title is romantic and the measured loudness builds strongly toward the final third, so the sequence moves from first looks into reciprocated affection rather than heartbreak.",
        },
        "shots": [
            ("C007", 2.5, "Woman in blue makes an expressive gesture in a bright room.", 8.9, "A playful, hopeful start fits the romantic lift."),
            ("C011", 2.0, "Woman watches the man closely with curious, receptive eyes.", 8.6, "Begins the connection with anticipation, not sadness."),
            ("C012", 2.0, "Woman turns a small smile toward the man.", 9.1, "Pays off the curious look with a visible positive reaction."),
            ("C014", 2.0, "The pair share a quiet look in a bright hallway.", 8.8, "Keeps the two characters connected as the tempo moves forward."),
            ("C023", 2.0, "Young man looks up with a warm, open expression.", 9.0, "A reciprocal reaction avoids a one-sided romantic montage."),
            ("C026", 2.0, "Couple lean together by an airplane window.", 9.3, "Clear affectionate imagery reinforces the song's love theme."),
            ("C031", 2.0, "Woman smiles softly while meeting the man's gaze outdoors.", 9.2, "A softer outdoor beat opens the visual space."),
            ("C033", 2.0, "The pair face each other in a lush garden.", 8.9, "A two-shot sustains the shared romantic moment."),
            ("ep4_0083", 2.3, "Couple exchange a soft look; the woman has a tender smile.", 8.8, "A tender transition leads into the stronger musical build."),
            ("ep4_0057", 4.5, "Couple stand close and hold hands while exchanging an intense gaze.", 9.0, "Hand contact gives the rising section a clear emotional step."),
            ("ep4_0058", 5.5, "Couple talk while holding hands; she leans against his shoulder.", 9.4, "The build resolves into relaxed closeness."),
            ("ep4_0059", None, "Couple embrace warmly, arms around each other.", 9.5, "Ends on an unmistakably affectionate image, not a sad or tearful one."),
        ],
    },
    {
        "id": "bangalore_comedy",
        "youtube_id": "TKOmUJwWnbo",
        "title": "Bangalore Days",
        "output": "Bangalore_Days_Comedy_1080x1080.mp4",
        "mood": "Playful, quick-cut social comedy; keep facial reactions light and end on a smile.",
        "analysis": {
            "tempo_bpm": 152.0,
            "rms_by_thirds": [0.134, 0.127, 0.117],
            "onset_strength_by_thirds": [1.476, 1.626, 1.691],
            "interpretation": "The fast pulse and rising onset activity suit short reaction cuts; the lower loudness toward the end allows a quick, friendly resolution.",
        },
        "shots": [
            ("C018", 1.8, "Young man handles a magazine in a bright room as a woman stands nearby.", 8.2, "A character-action opener sets up a light meet-cute beat."),
            ("C019", 1.8, "Woman in purple watches the man in a bright room.", 8.3, "A quick reaction follows the opening action."),
            ("C005", 1.5, "Young man in white smiles in a bright room.", 9.1, "A clear happy reaction keeps the comedy light."),
            ("C007", 1.7, "Woman in blue makes an expressive gesture.", 8.9, "A physical gesture gives the fast beat a visual punch."),
            ("C012", 1.5, "Woman turns a small, shy smile toward the man.", 9.2, "A positive reaction instead of a worried/sad face."),
            ("C023", 1.5, "Young man looks up with an open expression.", 8.8, "Quick counter-reaction maintains comic timing."),
            ("seg_0180", 1.4, "Man opens his arms in an animated, welcoming gesture.", 8.7, "A broad gesture functions as a visual punchline."),
            ("ep4_0027", 3.0, "Young man at a booth sips a drink with a relaxed look.", 8.0, "A short establishing pause resets the pace."),
            ("seg_0261", 5.1, "Bright restaurant/cafe group interaction with people moving through the space.", 8.6, "A wider social beat breaks up the close reaction shots."),
            ("ep4_0013", 2.8, "Couple at a bar table with animated expressions.", 8.6, "Returns to active social interaction."),
            ("ep4_0028", 2.0, "Woman touches her hair while a man pours a drink.", 8.5, "A small action cut adds visual variety."),
            ("ep4_0031", 2.2, "Small group at a club table sharing drinks.", 8.3, "A brief group reaction gives the sequence a comic ensemble feel."),
            ("ep4_0032", None, "Woman smiles while the man listens.", 9.2, "Finishes on the clearest positive expression in the social scene."),
        ],
    },
    {
        "id": "thookam_romance",
        "youtube_id": "6pNqHwezSIQ",
        "title": "En Raa Thookam Poochi",
        "output": "En_Raa_Thookam_Poochi_Romance_1080x1080.mp4",
        "mood": "Tender, intimate longing with a hopeful resolution; restrained rather than tragic.",
        "analysis": {
            "tempo_bpm": 123.0,
            "rms_by_thirds": [0.224, 0.228, 0.240],
            "spectral_centroid_by_thirds_hz": [2465.9, 2139.5, 2240.8],
            "interpretation": "The audio remains fairly even with a slight lift late; the title and K-drama-romance context suggest yearning, so close two-shots progress into hand-holding rather than crying or separation.",
        },
        "shots": [
            ("C011", 2.5, "Woman watches the man closely with a searching expression.", 8.5, "A quiet opening look fits the inward romantic tone."),
            ("C012", 1.8, "Woman turns a small smile toward the man.", 8.9, "A hint of hope softens the opening."),
            ("C014", 1.8, "The pair share a quiet look in a bright hallway.", 8.8, "Mutual attention keeps the emotion romantic rather than lonely."),
            ("C017", 2.0, "Woman holds the man's gaze from just behind him.", 8.4, "A restrained close two-shot provides a gentle emotional pause."),
            ("C026", 2.5, "Couple lean together by an airplane window.", 9.2, "A direct intimate image supports the love theme."),
            ("C031", 2.0, "Woman smiles softly while meeting the man's gaze outdoors.", 9.0, "The outdoor setting opens the sequence before its darker night beat."),
            ("C033", 2.0, "The pair face each other in a lush garden.", 8.7, "Sustains the romantic connection in a wider composition."),
            ("C039", 2.0, "Couple exchange an intense look in blue nightclub lighting.", 8.3, "A brief, dramatic color shift adds yearning without showing distress."),
            ("C041", 2.0, "The couple remain close in blue light, holding each other's gaze.", 8.4, "Continues the same visual moment rather than jumping to a different sad scene."),
            ("ep4_0057", None, "Couple stand close and hold hands while exchanging an intense gaze.", 9.2, "The final hand-hold gives the wistful build a hopeful, affectionate resolution."),
        ],
    },
    {
        "id": "endhayya_saami",
        "youtube_id": "hwpxAnMhFWI",
        "title": "Endhayya Saami (Ranabaali)",
        "output": "Endhayya_Saami_Ranabaali_1080x1080.mp4",
        "mood": "Grand romantic warmth; confident opening, rising social/affectionate peak, then a close embrace.",
        "analysis": {
            "tempo_bpm": 136.0,
            "rms_by_thirds": [0.127, 0.180, 0.171],
            "spectral_centroid_by_thirds_hz": [2254.5, 1882.6, 1511.8],
            "interpretation": "The strongest loudness is in the middle third and the ending becomes sonically darker/rounder; the sequence builds from confident expressions into closeness, then relaxes into an embrace.",
        },
        "shots": [
            ("C023", 1.8, "Young man looks up with a warm, open expression.", 8.8, "A confident, positive lead image starts the edit."),
            ("C005", 1.8, "Young man in white smiles in a bright room.", 9.1, "A clear happy expression keeps the opening from reading as brooding."),
            ("C007", 2.4, "Woman in blue makes an expressive gesture.", 8.9, "Adds lively movement as the music gathers."),
            ("C014", 1.8, "The pair share a quiet, amused look in a bright hallway.", 8.8, "Connects the two leads rather than isolating the hero."),
            ("C026", 2.0, "Couple lean together by an airplane window.", 9.2, "A warm romantic beat fits the song's couple-centered context."),
            ("C031", 2.0, "Woman smiles softly while meeting the man's gaze outdoors.", 9.1, "Carries the warmth into an open outdoor setting."),
            ("C033", 2.0, "The pair face each other in a lush garden.", 8.9, "Provides a two-shot as the instrumental energy rises."),
            ("seg_0180", 1.5, "Man opens his arms in an animated, welcoming gesture.", 8.9, "A strong physical gesture marks the energetic middle."),
            ("seg_0261", 4.0, "Bright restaurant/cafe group interaction with people moving through the space.", 8.7, "A wider social moment opens the peak without inserting conflict."),
            ("ep4_0013", 3.0, "Couple at a bar table with animated expressions.", 8.7, "Returns focus to the pair as the energy holds."),
            ("ep4_0057", 3.0, "Couple stand close and hold hands while exchanging an intense gaze.", 9.0, "Builds intimacy on the way out of the peak."),
            ("ep4_0058", None, "Couple hold hands and she leans against his shoulder.", 9.4, "A longer embrace resolves the lower-energy ending warmly."),
        ],
    },
]


def run(command):
    return subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def probe(path):
    data = json.loads(
        run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(path),
            ]
        ).stdout
    )
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    return data, video, audio


def resolve_unique(folder, prefix, suffix):
    matches = sorted(
        path
        for path in folder.iterdir()
        if path.is_file() and prefix in path.name and path.suffix.lower() == suffix
    )
    if len(matches) != 1:
        raise RuntimeError(f"Expected one file for {prefix}; found {len(matches)}")
    return matches[0]


def phase_for(position):
    if position < 0.18:
        return "opening"
    if position < 0.60:
        return "build"
    if position < 0.84:
        return "peak"
    return "resolve"


def build_schedule(track):
    audio = resolve_unique(MUSIC_DIR, track["youtube_id"], ".mp3")
    audio_data, _, audio_stream = probe(audio)
    if audio_stream is None:
        raise RuntimeError(f"No audio stream in {audio}")
    audio_duration = float(audio_data["format"]["duration"])
    total_frames = math.ceil(audio_duration * FPS - 1e-9)

    pending = []
    requested_frames = 0
    for clip_id, duration, description, score, rationale in track["shots"]:
        clip = resolve_unique(POOL, clip_id, ".mov")
        source_data, video_stream, _ = probe(clip)
        if video_stream is None:
            raise RuntimeError(f"No video stream in {clip}")
        source_duration = float(source_data["format"]["duration"])
        frames = None if duration is None else max(1, round(duration * FPS))
        if frames is not None:
            requested_frames += frames
        pending.append(
            {
                "clip_id": clip_id,
                "clip_path": clip,
                "source_duration": source_duration,
                "frames": frames,
                "description": description,
                "score": score,
                "rationale": rationale,
            }
        )

    if len({item["clip_id"] for item in pending}) != len(pending):
        raise RuntimeError(f"Repeated clip within {track['id']}")
    if requested_frames > total_frames:
        raise RuntimeError(
            f"Planned shots exceed {track['id']} music by "
            f"{requested_frames - total_frames} frames"
        )
    if pending[-1]["frames"] is None:
        pending[-1]["frames"] = total_frames - requested_frames
    elif requested_frames < total_frames:
        pending[-1]["frames"] += total_frames - requested_frames

    timeline = []
    cursor = 0
    for item in pending:
        frame_count = item["frames"]
        if frame_count < 1:
            raise RuntimeError(f"Empty shot in {track['id']}: {item['clip_id']}")
        output_duration = frame_count / FPS
        available = item["source_duration"] - 0.02
        if available <= 0:
            raise RuntimeError(f"Clip is too short to trim safely: {item['clip_path']}")
        if output_duration <= available:
            speed = 1.0
            source_in = 0.0
            source_out = output_duration
        else:
            speed = available / output_duration
            if speed < MIN_SLOW_SPEED:
                raise RuntimeError(
                    f"{track['id']} / {item['clip_id']} would require "
                    f"{speed:.3f}x playback"
                )
            source_in = 0.0
            source_out = available
        item.update(
            {
                "output_start_frame": cursor,
                "output_end_frame": cursor + frame_count,
                "output_start": cursor / FPS,
                "output_end": (cursor + frame_count) / FPS,
                "output_duration": output_duration,
                "source_in": source_in,
                "source_out": source_out,
                "playback_speed": speed,
                "action": "slow" if speed < 0.999 else "trim",
                "phase": phase_for(cursor / total_frames),
            }
        )
        timeline.append(item)
        cursor += frame_count

    if cursor != total_frames:
        raise RuntimeError(f"Timeline length mismatch in {track['id']}")
    track_result = {
        "audio": audio,
        "audio_duration": audio_duration,
        "audio_probe": audio_data,
        "total_frames": total_frames,
        "timeline": timeline,
    }
    return track_result


def render_track(track, schedule):
    output = OUT_DIR / track["output"]
    with tempfile.TemporaryDirectory(prefix=f"{track['id']}_", dir=OUT_DIR) as tmp_name:
        tmp = Path(tmp_name)
        segment_paths = []
        for index, item in enumerate(schedule["timeline"], start=1):
            segment = tmp / f"shot_{index:03d}.mp4"
            speed = item["playback_speed"]
            graph = (
                f"[0:v]trim=start={item['source_in']:.6f}:end={item['source_out']:.6f},"
                f"setpts=(PTS-STARTPTS)/{speed:.9f},fps={FPS},split=2[bg][fg];"
                f"[bg]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
                f"crop={WIDTH}:{HEIGHT},boxblur=24:12,eq=brightness=-0.08:saturation=0.82[bgv];"
                f"[fg]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease:"
                f"flags=lanczos,format=rgba[fgv];"
                f"[bgv][fgv]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p[outv]"
            )
            run(
                [
                    "ffmpeg",
                    "-y",
                    "-i",
                    str(item["clip_path"]),
                    "-filter_complex",
                    graph,
                    "-map",
                    "[outv]",
                    "-an",
                    "-frames:v",
                    str(item["output_end_frame"] - item["output_start_frame"]),
                    "-c:v",
                    "libx264",
                    "-preset",
                    "fast",
                    "-crf",
                    "20",
                    "-r",
                    str(FPS),
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    str(segment),
                ]
            )
            segment_paths.append(segment)
            print(f"{track['id']}: rendered shot {index}/{len(schedule['timeline'])}")

        concat_list = tmp / "concat.txt"
        concat_list.write_text(
            "".join(f"file '{path.resolve().as_posix()}'\n" for path in segment_paths),
            encoding="utf-8",
        )
        concat = tmp / "picture.mp4"
        run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_list),
                "-c:v",
                "copy",
                str(concat),
            ]
        )
        run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(concat),
                "-i",
                str(schedule["audio"]),
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "libmp3lame",
                "-b:a",
                "192k",
                "-t",
                f"{schedule['audio_duration']:.6f}",
                "-shortest",
                "-movflags",
                "+faststart",
                str(output),
            ]
        )
    return output


def validate_output(path, track, schedule):
    data, video, audio = probe(path)
    if video is None or audio is None:
        raise RuntimeError(f"Missing video/audio stream in {path}")
    if video["codec_name"] != "h264":
        raise RuntimeError(f"Unexpected video codec in {path}: {video['codec_name']}")
    if (int(video["width"]), int(video["height"])) != (WIDTH, HEIGHT):
        raise RuntimeError(f"Unexpected dimensions in {path}")
    if video.get("r_frame_rate") != f"{FPS}/1":
        raise RuntimeError(f"Unexpected frame rate in {path}: {video.get('r_frame_rate')}")
    if audio["codec_name"] != "mp3":
        raise RuntimeError(f"Unexpected audio codec in {path}: {audio['codec_name']}")
    duration = float(data["format"]["duration"])
    if abs(duration - schedule["audio_duration"]) > 0.15:
        raise RuntimeError(
            f"Duration mismatch in {path}: {duration:.3f}s vs "
            f"{schedule['audio_duration']:.3f}s"
        )
    run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "null", "-"])
    print(
        f"PASS {track['id']}: {WIDTH}x{HEIGHT}, {FPS}fps, H.264 + MP3, "
        f"{duration:.3f}s, full decode clean"
    )
    return {
        "file": str(path),
        "duration_seconds": round(duration, 3),
        "video": {
            "codec": video["codec_name"],
            "width": int(video["width"]),
            "height": int(video["height"]),
            "frame_rate": video["r_frame_rate"],
        },
        "audio": {
            "codec": audio["codec_name"],
            "sample_rate": audio.get("sample_rate"),
            "channels": audio.get("channels"),
        },
        "decode_test": "passed",
    }


def write_edit_order(schedules):
    csv_path = OUT_DIR / "edit_order.csv"
    fields = [
        "edit_id",
        "track_title",
        "music_mood",
        "order",
        "output_start_sec",
        "output_end_sec",
        "output_duration_sec",
        "music_phase",
        "clip_id",
        "clip_filename",
        "clip_description",
        "source_in_sec",
        "source_out_sec",
        "playback_speed",
        "action",
        "selection_fit_score_10",
        "selection_rationale",
    ]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for track, schedule in schedules:
            for order, item in enumerate(schedule["timeline"], start=1):
                writer.writerow(
                    {
                        "edit_id": track["id"],
                        "track_title": track["title"],
                        "music_mood": track["mood"],
                        "order": order,
                        "output_start_sec": f"{item['output_start']:.3f}",
                        "output_end_sec": f"{item['output_end']:.3f}",
                        "output_duration_sec": f"{item['output_duration']:.3f}",
                        "music_phase": item["phase"],
                        "clip_id": item["clip_id"],
                        "clip_filename": item["clip_path"].name,
                        "clip_description": item["description"],
                        "source_in_sec": f"{item['source_in']:.3f}",
                        "source_out_sec": f"{item['source_out']:.3f}",
                        "playback_speed": f"{item['playback_speed']:.3f}",
                        "action": item["action"],
                        "selection_fit_score_10": f"{item['score']:.1f}",
                        "selection_rationale": item["rationale"],
                    }
                )
    return csv_path


def main():
    if not POOL.is_dir():
        raise FileNotFoundError(f"Clip pool not found: {POOL}")
    if not MUSIC_DIR.is_dir():
        raise FileNotFoundError(f"Music folder not found: {MUSIC_DIR}")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("ffmpeg and ffprobe must be available on PATH")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    schedules = [(track, build_schedule(track)) for track in TRACKS]
    csv_path = write_edit_order(schedules)
    results = []
    for track, schedule in schedules:
        output = render_track(track, schedule)
        result = validate_output(output, track, schedule)
        result.update(
            {
                "edit_id": track["id"],
                "track_title": track["title"],
                "music_file": str(schedule["audio"]),
                "music_duration_seconds": round(schedule["audio_duration"], 3),
                "song_mood_and_arc": track["mood"],
                "acoustic_analysis": track["analysis"],
                "total_timeline_frames": schedule["total_frames"],
                "unique_clips": len(schedule["timeline"]),
                "timeline_contiguous": True,
                "clips": [
                    {
                        "order": index,
                        "filename": item["clip_path"].name,
                        "source_in": round(item["source_in"], 3),
                        "source_out": round(item["source_out"], 3),
                        "playback_speed": round(item["playback_speed"], 3),
                        "output_start": round(item["output_start"], 3),
                        "output_end": round(item["output_end"], 3),
                        "phase": item["phase"],
                        "selection_rationale": item["rationale"],
                    }
                    for index, item in enumerate(schedule["timeline"], start=1)
                ],
            }
        )
        results.append(result)

    manifest = {
        "project": "Must Date The Playboy — five square music edits",
        "source_pool": str(POOL),
        "pool_file_count": len(list(POOL.glob("*.mov"))),
        "source_description_csv": str(
            ROOT / "clip details for edit" / "clip_details_must_date_the_playboy.csv"
        ),
        "frame": f"{WIDTH}x{HEIGHT}",
        "frame_rate": FPS,
        "framing": "Full source image fitted without cropping; blurred, darkened fill behind it.",
        "audio_policy": "Complete requested track; source clip audio removed; MP3 192 kb/s.",
        "music_analysis_method": (
            "Track context/title plus local librosa 0.11.0 measurements at 22.05 kHz "
            "(tempo, RMS loudness, onset strength, and spectral centroid by thirds). "
            "These are editorial mood cues, not a claim that signal features alone "
            "identify lyrical meaning."
        ),
        "selection_method": (
            "Reviewed contact sheets for the full 204-file pool, then selected and "
            "ordered shots by visible expression, story fit, setting, and each track's "
            "emotional/energy arc. Positive tracks avoid the visibly sad/worried shots "
            "even where older automatic labels called them happy."
        ),
        "edit_order_csv": str(csv_path),
        "outputs": results,
    }
    manifest_path = OUT_DIR / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Edit order: {csv_path}")
    print(f"Manifest: {manifest_path}")
    print("All five edits rendered and verified.")


if __name__ == "__main__":
    main()
