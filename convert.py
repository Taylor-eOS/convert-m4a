import os
from pydub import AudioSegment

def convert_to_mp3(input_file, output_file, vbr_quality):
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="mp3", parameters=["-q:a", str(vbr_quality)])

def get_m4a_files(input_path):
    if os.path.isfile(input_path):
        if input_path.lower().endswith(".m4a"):
            return [input_path]
        return []
    return sorted(os.path.join(input_path, f) for f in os.listdir(input_path) if f.lower().endswith(".m4a"))

def main():
    input_path = input("Input folder or file: ").strip()
    quality_input = input("VBR quality level (0=best, 9=worst, default=2): ").strip()
    try:
        vbr_quality = int(quality_input)
        if not 0 <= vbr_quality <= 9:
            raise ValueError
    except ValueError:
        vbr_quality = 2
    files = get_m4a_files(input_path)
    total = len(files)
    if total == 0:
        print("No .m4a files found.")
        return
    errors = []
    for i, input_file in enumerate(files, 1):
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = os.path.join(os.path.dirname(input_file), base_name + ".mp3")
        if not os.path.exists(input_file):
            print(f"[{i}/{total}] Skipping {os.path.basename(input_file)} (file disappeared)")
            continue
        print(f"[{i}/{total}] Converting {os.path.basename(input_file)}...")
        try:
            convert_to_mp3(input_file, output_file, vbr_quality)
            os.remove(input_file)
            print(f"[{i}/{total}] Done → {output_file}")
        except Exception as e:
            errors.append((os.path.basename(input_file), str(e)))
            print(f"[{i}/{total}] ERROR: {e}")
    if errors:
        print(f"\n{len(errors)} file(s) failed:")
        for name, msg in errors:
            print(f"  {name}: {msg}")

if __name__ == "__main__":
    main()

