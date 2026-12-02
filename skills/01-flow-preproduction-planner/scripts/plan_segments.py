#!/usr/bin/env python3
"""Deterministic 10-second segment calculator and filename generator for Google Flow."""

import argparse
import json
import math
import re


FILENAME_PATTERN = re.compile(r"^[0-9]{2}_[a-z0-9_]+(?:-[0-9]{2,3}s)?[a-z0-9_]*\.(png|mp4|mp3|wav)$")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return slug or "untitled"


def recommend_flow_model(dur_s: int) -> str:
    if dur_s == 10:
        return "Omni Flash 1.2 (10s, 360p draft -> 720p/1080p)"
    if dur_s in (4, 6, 8):
        return f"Omni Flash 1.2 or Veo 3.1 Lite ({dur_s}s, 360p draft -> 720p/1080p)"
    if 3 <= dur_s <= 9:
        nearest_veo = min((v for v in (4, 6, 8) if v >= dur_s), default=8)
        return (
            f"Omni Flash 1.2 ({dur_s}s native, 360p draft -> 720p/1080p) "
            f"or Veo 3.1 Lite ({nearest_veo}s trimmed to {dur_s}s in Scenebuilder)"
        )
    if 11 <= dur_s <= 15:
        return f"Omni Flash 1.2 paid plan ({dur_s}s / Omni Extend) or Veo 3.1 8s + Extend"
    if dur_s < 3:
        return f"Generate 3s (Omni Flash 1.2) or 4s (Veo 3.1 Lite) and trim to {dur_s}s in Scenebuilder"
    return f"Split {dur_s}s into <=10s segments or chain via Veo 3.1 Extend in Scenebuilder"


def plan_segments(
    total_seconds: int,
    project_slug: str,
    segment_len: int = 10,
    characters: list[str] | None = None,
    locations: list[str] | None = None,
    bgm_mood: str = "cinematic_instrumental",
) -> dict:
    if total_seconds <= 0:
        raise ValueError("Total duration must be greater than 0 seconds.")
    if segment_len <= 0:
        raise ValueError("Segment length must be greater than 0 seconds.")

    project = slugify(project_slug)
    mood_slug = slugify(bgm_mood)
    num_segments = math.ceil(total_seconds / segment_len)
    time_width = 3 if total_seconds >= 100 else 2

    loc_files = []
    for idx, loc in enumerate(locations or ["main_location"], start=1):
        loc_files.append(f"00_loc_{idx:02d}_{slugify(loc)}.png")

    char_files = []
    for idx, ch in enumerate(characters or ["protagonist_main_look"], start=1):
        char_files.append(f"00_char_{idx:02d}_{slugify(ch)}_turnaround.png")

    segments = []
    for i in range(num_segments):
        seg_num = i + 1
        start_s = i * segment_len
        end_s = min((i + 1) * segment_len, total_seconds)
        dur_s = end_s - start_s
        prefix = f"{seg_num:02d}_seg{seg_num:02d}_{start_s:0{time_width}d}s-{end_s:0{time_width}d}s"
        segments.append(
            {
                "segment_index": seg_num,
                "start_sec": start_s,
                "end_sec": end_s,
                "duration_sec": dur_s,
                "recommended_model": recommend_flow_model(dur_s),
                "filenames": {
                    "start_frame": f"{prefix}_01_start_scene.png",
                    "end_frame": f"{prefix}_02_end_scene.png",
                    "video_clip": f"{prefix}_03_video_action.mp4",
                },
            }
        )

    return {
        "project_slug": project,
        "total_seconds": total_seconds,
        "segment_length_sec": segment_len,
        "total_segments": num_segments,
        "cover_filename": f"00_cover_01_{project}.png",
        "location_files": loc_files,
        "character_files": char_files,
        "bgm_filename": f"90_bgm_01_{mood_slug}_{total_seconds:0{time_width}d}s.mp3",
        "ending_filename": f"98_ending_01_{project}.png",
        "final_filename": f"99_final_{project}_{total_seconds:0{time_width}d}s.mp4",
        "segments": segments,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan 10s Google Flow segments and filenames.")
    parser.add_argument("--duration", type=int, required=True, help="Total video duration in seconds.")
    parser.add_argument("--project", type=str, default="flow_project", help="Human-readable English project slug.")
    parser.add_argument("--segment-len", type=int, default=10, help="Seconds per segment (default: 10).")
    parser.add_argument("--characters", nargs="*", help="Character look slugs, e.g., advisor_chen grad_student_xiaoqi.")
    parser.add_argument("--locations", nargs="*", help="Empty location slugs, e.g., law_college_seminar_room.")
    parser.add_argument("--bgm-mood", type=str, default="cinematic_instrumental", help="BGM mood slug.")
    args = parser.parse_args()
    result = plan_segments(
        total_seconds=args.duration,
        project_slug=args.project,
        segment_len=args.segment_len,
        characters=args.characters,
        locations=args.locations,
        bgm_mood=args.bgm_mood,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
