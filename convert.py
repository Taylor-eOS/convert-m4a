import os
from pydub import AudioSegment

input_path = input('Input folder or file: ').strip()

quality_input = input('VBR quality level (0=best, 9=worst, default=2): ').strip()
try:
    vbr_quality = int(quality_input)
    if not 0 <= vbr_quality <= 9:
        raise ValueError
except ValueError:
    vbr_quality = 2

output_dir = os.path.join(
    os.path.dirname(input_path) if os.path.isfile(input_path) else input_path,
    "mp3_output"
)
os.makedirs(output_dir, exist_ok=True)

def convert_to_mp3(input_file, output_file, vbr_quality):
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="mp3", parameters=["-q:a", str(vbr_quality)])

def get_m4a_files(input_path):
    if os.path.isfile(input_path):
        if input_path.lower().endswith(".m4a"):
            return [input_path]
        return []
    return [
        os.path.join(input_path, f)
        for f in os.listdir(input_path)
        if f.lower().endswith(".m4a")
    ]

files = get_m4a_files(input_path)
total = len(files)

if total == 0:
    print("No .m4a files found.")
else:
    for i, input_file in enumerate(files, 1):
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = os.path.join(output_dir, base_name + ".mp3")
        if os.path.exists(output_file):
            print(f"[{i}/{total}] Skipping {os.path.basename(input_file)} (already exists)")
            continue
        print(f"[{i}/{total}] Converting {os.path.basename(input_file)}...")
        convert_to_mp3(input_file, output_file, vbr_quality)
        print(f"[{i}/{total}] Done → {output_file}")

