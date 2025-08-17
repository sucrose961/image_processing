import subprocess

# 파일 리스트 생성
with open("file_list.txt", "w") as f:
    f.write("file 'output0.mp4'\n")
    f.write("file 'output1.mp4'\n")

# FFmpeg 병합 명령어
ffmpeg_cmd = [
    "ffmpeg",
    "-f", "concat",
    "-safe", "0",
    "-i", "file_list.txt",
    "-c", "copy",
    "merged_output.mp4"
]

# 실행
try:
    subprocess.run(ffmpeg_cmd, check=True)
    print("✅ 병합 완료: merged_output.mp4")
except subprocess.CalledProcessError as e:
    print("❌ 병합 중 오류 발생:", e)
