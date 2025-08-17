import subprocess

# FFmpeg 명령어 구성
ffmpeg_cmd = [
    "ffmpeg",
    "-start_number", "1001",
    "-i", "%04d.exr",
    "-c:v", "libx264",
    "-crf", "18",
    "-pix_fmt", "yuv420p",
    "output.mp4"
]

# FFmpeg 실행
try:
    subprocess.run(ffmpeg_cmd, check=True)
    print("✅ 영상 생성 완료: output.mp4")
except subprocess.CalledProcessError as e:
    print("❌ FFmpeg 실행 중 오류 발생:", e)
