中文：概述
该格式为 HOOKSOFT 处女作《雨あがりの猫たちへ》使用的自研图像封包。  
所有像素数据均为**未压缩** RGB 位图，部分文件末尾可能包含 3 字节无关填充。

## 文件头 (12 字节, 小端序)

| 偏移 | 大小 | 描述 |
|------|------|------|
| 0x00 | 2    | 签名，固定为 `KG` (0x4B47) |
| 0x02 | 2    | 图像宽度 (像素) |
| 0x04 | 2    | 图像高度 (像素) |
| 0x06 | 2    | 保留 (通常为 0x0000) |
| 0x08 | 4    | 解压后大小 (宽度 × 高度 × 3) |
| 0x0C | ...  | 像素数据 (RGB) |

## 像素数据

- 顺序：**RGB** (每像素 3 字节，R,G,B)
- 排列：**行翻转** (第一行数据对应图像最底部一行)
- 总字节数 = `宽度 × 高度 × 3`
- 如果文件在像素数据后还有剩余字节 (通常 ≤3)，直接忽略

## 提取流程

1. 读取文件头，获取宽度、高度。
2. 校验签名 `KG`。
3. 从偏移 12 开始读取 `宽度 × 高度 × 3` 字节作为 RGB 像素。
4. 垂直翻转图像。
5. 保存为 PNG 等格式。

## 示例

- 文件：`ame_b000.KGD`
  - 宽度 640，高度 480
  - 像素数据 921600 字节，文件实际数据区 921603 字节 (忽略末尾 3 字节)
  - 直接读取 921600 字节，翻转，得到正确图像

EN： Header (12 bytes)

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00 | 2 | char[2] | Magic bytes "KG" |
| 0x02 | 2 | uint16 (LE) | Image width |
| 0x04 | 2 | uint16 (LE) | Image height |
| 0x06 | 2 | uint16 (LE) | Reserved (usually 0x0000) |
| 0x08 | 4 | uint32 (LE) | Uncompressed size (width × height × 3) |

## Data
- Pixel data immediately follows the header.
- Pixels are stored in **RGB** byte order (not BGR).
- Rows are stored **bottom-to-top** (the first row in the file corresponds to the bottom row of the image).
- The total pixel data is exactly `width × height × 3` bytes.

## Optional trailer
Some `.kgd` files have 3 extra bytes appended after the pixel data.  
These bytes are not part of the image and should be ignored.