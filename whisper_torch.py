import whisper
import torch
import subprocess
import os

def extract_audio_from_mp4(mp4_path, audio_path="extracted_audio.wav"):
    command = [
        "ffmpeg",
        "-y",
        "-i", mp4_path,
        "-ar", "16000",
        "-ac", "1",
        audio_path
    ]
    subprocess.run(command, check=True)
    return audio_path

def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{milliseconds:03}"

def save_as_srt(segments, output_path="output.srt"):
    with open(output_path, "w", encoding="utf-8") as f:
        for i, segment in enumerate(segments, start=1):
            start = format_timestamp(segment["start"])
            end = format_timestamp(segment["end"])
            text = segment["text"].strip()

            f.write(f"{i}\n")
            f.write(f"{start} --> {end}\n")
            f.write(f"{text}\n\n")
    print(f"SRT saved to: {output_path}")

def transcribe_and_translate(audio_path, model_size="medium"):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    model = whisper.load_model(model_size, device=device)
    result = model.transcribe(audio_path, task="translate", verbose=False)

    print("Translated text:")
    print(result["text"])
    save_as_srt(result["segments"])
    return result["text"]

if __name__ == "__main__":
    mp4_file = "video_file.mp4"
    audio_file = extract_audio_from_mp4(mp4_file)
    transcribed_text = transcribe_and_translate(audio_file)
    os.remove(audio_file)
