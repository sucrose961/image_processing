import re
from pathlib import Path
from deep_translator import GoogleTranslator

def translate_lines_in_batches(lines, batch_size=10):
    """lines 리스트를 batch_size만큼 묶어 한 번에 번역"""
    translated_lines = []

    for i in range(0, len(lines), batch_size):
        batch = lines[i:i+batch_size]
        joined_text = '\n'.join(batch)
        
        try:
            translated = GoogleTranslator(source='en', target='ko').translate(joined_text)
            split_translated = translated.split('\n')

            # 줄 수가 안 맞을 경우 예외 처리
            if len(split_translated) != len(batch):
                print(f"⚠️ 줄 수 불일치: 원본 {len(batch)}줄 → 번역 {len(split_translated)}줄")
                # 보정: 부족하면 빈 줄 채우기
                while len(split_translated) < len(batch):
                    split_translated.append("")
                while len(split_translated) > len(batch):
                    split_translated = split_translated[:len(batch)]
        except Exception as e:
            print(f"❌ 번역 실패: {e}")
            split_translated = ["(번역 실패)"] * len(batch)

        translated_lines.extend(split_translated)

    return translated_lines

def parse_srt(file_path):
    """SRT 파일 파싱"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = re.compile(r"(\d+)\n([\d:,]+ --> [\d:,]+)\n(.+?)(?=\n\n|\Z)", re.DOTALL)
    matches = pattern.findall(content)

    subtitles = []
    for number, timestamp, text in matches:
        text = text.replace('\n', ' ').strip()
        subtitles.append({
            'number': number,
            'timestamp': timestamp,
            'text': text
        })

    return subtitles

def write_dual_srt(subtitles, translations, output_path):
    """영어 + 한글 자막 병기하여 색상 포함해서 저장"""
    with open(output_path, 'w', encoding='utf-8') as f:
        for sub, translated in zip(subtitles, translations):
            f.write(f"{sub['number']}\n")
            f.write(f"{sub['timestamp']}\n")
            f.write(f"<font color=\"yellow\">{sub['text']}</font>\n")
            f.write(f"<font color=\"white\">{translated}</font>\n\n")

def main(input_srt, output_srt):
    subtitles = parse_srt(input_srt)
    english_lines = [sub['text'] for sub in subtitles]

    print(f"🔄 총 {len(english_lines)}줄 자막을 10줄씩 번역 중...")
    translated_lines = translate_lines_in_batches(english_lines, batch_size=10)

    write_dual_srt(subtitles, translated_lines, output_srt)
    print(f"✅ 병기 자막 저장 완료: {output_srt}")

if __name__ == '__main__':
    input_srt_file = r'C:\Users\USER\Desktop\output.srt'
    output_srt_file = r'C:\Users\USER\Desktop\dual_subtitles.srt'
    main(input_srt_file, output_srt_file)
