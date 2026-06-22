#  雨上がりの猫たちへ KGD 解包 / 雨上がりの猫たちへ KGD Extractor / 雨上がりの猫たちへ .kgd 抽出ツール

[中文](#chinese) | [English](#english) | [日本語](#japanese)

---

<a id="chinese"></a>
## 🇨🇳 中文

### 简介
本工具用于提取 HOOKSOFT 2001 年视觉小说 **《雨あがりの猫たちへ》** 中的 `.kgd` 图像文件。

该游戏使用自研引擎，封包格式冷门，长久以来没有公开的提取工具。此脚本可直接将 `.kgd` 文件转换为标准 PNG 图片。

### 格式说明
`.kgd` 文件结构：

| 偏移 | 大小 | 说明 |
|------|------|------|
| 0x00 | 2    | 签名 `KG` |
| 0x02 | 2    | 宽度（小端序） |
| 0x04 | 2    | 高度（小端序） |
| 0x06 | 2    | 保留（忽略） |
| 0x08 | 4    | 数据大小（宽 × 高 × 3） |
| 0x0C | ...  | RGB 像素数据（上下翻转） |

部分文件末尾可能多出 3 字节，直接丢弃即可。

### 环境要求
- Python 3.6 或更高版本
- Pillow 库：`pip install pillow`

### 使用方法
将脚本放在 `.kgd` 文件所在目录，运行：
```bash
python extract_kgd.py
```
提取的 PNG 将保存在 `kgd_output` 文件夹。

也可指定路径：
```bash
python extract_kgd.py /path/to/game
```

### 许可证
MIT License

### 免责声明
本工具仅供学习、研究和技术交流。游戏内所有资源版权归 HOOKSOFT 所有。请勿用于商业用途，提取的文件请在 24 小时内删除。

---

<a id="english"></a>
## en English

### Introduction
This tool extracts `.kgd` image files from HOOKSOFT's 2001 visual novel **"Ameagari no Neko-tachi e" (雨あがりの猫たちへ)**.

The game uses a proprietary engine and its archives could not be opened by existing generic tools. This script converts `.kgd` files directly to standard PNG images.

### Format Details
`.kgd` file structure:

| Offset | Size | Description |
|--------|------|-------------|
| 0x00   | 2    | Signature `KG` |
| 0x02   | 2    | Width (little-endian) |
| 0x04   | 2    | Height (little-endian) |
| 0x06   | 2    | Reserved (ignored) |
| 0x08   | 4    | Uncompressed size (width × height × 3) |
| 0x0C   | ...  | RGB pixel data (vertically flipped) |

Some files may have 3 extra trailing bytes; they are ignored.

### Requirements
- Python 3.6+
- Pillow: `pip install pillow`

### Usage
Place the script next to your `.kgd` files and run:
```bash
python extract_kgd.py
```
Extracted PNGs will appear in the `kgd_output` folder.

To specify a directory:
```bash
python extract_kgd.py /path/to/game
```

### License
MIT License

### Disclaimer
This tool is for educational and research purposes only. All in-game assets are copyrighted by HOOKSOFT. Do not use for commercial purposes. Delete extracted files within 24 hours.

---

<a id="japanese"></a>
## 🇯🇵 日本語

### 概要
このツールは HOOKSOFT が 2001 年に発売したビジュアルノベル **「雨あがりの猫たちへ」** の `.kgd` 画像ファイルを抽出するものです。

本作は独自エンジンを使用しており、これまで汎用ツールでは画像を取り出せませんでした。このスクリプトで `.kgd` ファイルを直接 PNG に変換できます。

### フォーマット
`.kgd` ファイル構造：

| オフセット | サイズ | 説明 |
|------------|--------|------|
| 0x00       | 2      | シグネチャ `KG` |
| 0x02       | 2      | 画像の幅（リトルエンディアン） |
| 0x04       | 2      | 画像の高さ（リトルエンディアン） |
| 0x06       | 2      | 予約領域（無視） |
| 0x08       | 4      | データサイズ（幅 × 高さ × 3） |
| 0x0C       | ...    | RGB ピクセルデータ（上下反転） |

ファイルの末尾に 3 バイトのゴミが付く場合がありますが、無視してください。

### 必要条件
- Python 3.6 以上
- Pillow: `pip install pillow`

### 使い方
`.kgd` ファイルと同じフォルダにスクリプトを置き、以下を実行：
```bash
python extract_kgd.py
```
`kgd_output` フォルダに PNG が生成されます。

フォルダを指定する場合：
```bash
python extract_kgd.py /path/to/game
```

### ライセンス
MIT License

### 免責事項
本ツールは学習・研究目的でのみご利用ください。ゲーム内の全アセットの著作権は HOOKSOFT に帰属します。商用利用は禁止、抽出したファイルは 24 時間以内に削除してください。
```

---
