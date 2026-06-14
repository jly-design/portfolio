# -*- coding: utf-8 -*-
"""
Video compression script - H.265 (HEVC) encoding
Keeps content and quality, reduces size by ~40-60%
"""
import os
import subprocess
import sys

VIDEOS = [
    "动态视觉/借灯预告片.mp4",
    "动态视觉/汽车广告.mp4",
    "动态视觉/童心映忠魂预告.mp4",
    "动态视觉/键盘广告.mp4",
]

def find_ffmpeg():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except:
        return None

def compress_video(input_path, output_path, ffmpeg_path):
    cmd = [
        ffmpeg_path,
        "-i", input_path,
        "-c:v", "libx265",
        "-crf", "28",
        "-preset", "medium",
        "-c:a", "aac",
        "-b:a", "128k",
        "-y",
        output_path
    ]
    print(f"Compressing: {input_path}")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr[-500:] if len(result.stderr) > 500 else result.stderr}")
        return False
    
    out_size = os.path.getsize(output_path) / (1024 * 1024)
    in_size = os.path.getsize(input_path) / (1024 * 1024)
    ratio = (1 - out_size / in_size) * 100
    print(f"DONE: {in_size:.1f}MB -> {out_size:.1f}MB (saved {ratio:.0f}%)")
    return True

def main():
    ffmpeg_path = find_ffmpeg()
    if not ffmpeg_path or not os.path.exists(ffmpeg_path):
        print("ERROR: ffmpeg not found")
        sys.exit(1)
    print(f"Using ffmpeg: {ffmpeg_path}")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    success_count = 0
    
    for video_path in VIDEOS:
        full_input = os.path.join(base_dir, video_path)
        
        if not os.path.exists(full_input):
            print(f"WARN: File not found: {full_input}")
            continue
        
        output_dir, filename = os.path.split(full_input)
        name, ext = os.path.splitext(filename)
        output_path = os.path.join(output_dir, f"{name}_compressed{ext}")
        
        if compress_video(full_input, output_path, ffmpeg_path):
            success_count += 1
        print()
    
    print("=" * 50)
    print(f"Result: {success_count}/{len(VIDEOS)} compressed successfully")
    
    if success_count == len(VIDEOS):
        print("")
        print("=== Next Steps ===")
        print("1. Compressed files have _compressed suffix")
        print("2. Check playback quality, then I will replace originals")
        print("3. Push to Gitee and enable Pages")

if __name__ == "__main__":
    main()
