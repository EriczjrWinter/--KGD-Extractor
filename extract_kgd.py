import struct
from pathlib import Path
from PIL import Image

def extract_kgd(filepath, out_dir):
    with open(filepath, "rb") as f:
        data = f.read()

    if data[:2] != b'KG':
        return
    width = struct.unpack("<H", data[2:4])[0]
    height = struct.unpack("<H", data[4:6])[0]
    uncomp_size = struct.unpack("<I", data[8:12])[0]

    header_size = 12
    pixels = data[header_size:header_size + uncomp_size]

    # 原始像素为 RGB，需垂直翻转
    img = Image.frombytes("RGB", (width, height), pixels)
    img = img.transpose(Image.FLIP_TOP_BOTTOM)

    out_path = out_dir / f"{filepath.stem}.png"
    img.save(out_path)
    print(f"提取成功: {out_path}")

if __name__ == "__main__":
    import sys
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    out_dir = Path("kgd_output")
    out_dir.mkdir(exist_ok=True)
    for f in target.glob("*.kgd"):
        extract_kgd(f, out_dir)