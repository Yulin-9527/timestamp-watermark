# 影片時間戳水印 for MACOS

本工具使用 Python 與 FFmpeg 為影片添加精確的每秒更新時間戳水印，支援四個角落定位與字型大小調整，適用於監控、實驗紀錄與自動化流程。

## 功能特色

- ✅ 使用者互動輸入，支援預設值
- ✅ 格式錯誤自動回退至預設
- ✅ 四角落定位：左上、右上、左下、右下
- ✅ 可自訂字型大小（8–72）
- ✅ 自動生成 SRT 字幕並嵌入
- ✅ 處理完成後顯示明確提示
- ✅ 臨時檔案自動清除

## 使用方式

### 1. 環境需求

- Python 3.6+
- FFmpeg 已安裝且加入系統 PATH
- 輸入影片檔案（如 MP4、AVI、MKV）

安裝指令：
pip install ffmpeg-python


### 2. 執行步驟

#### clone and execute

##### git clone https://github.com/Yulin-9527/timestamp-watermark.git
##### cd timestamp-watermark
##### python add_timestamp.py


### 3. 使用者參數

| 參數 | 說明 | 預設值 | 支援輸入 |
|------|------|--------|---------|
| `input_file` | 輸入影片檔名 | `input.mp4` | `my_video.mp4` |
| `output_file` | 輸出影片檔名 | `output.mp4` | `tagged_video.mp4` |
| `start_datetime_str` | 起始時間 | `2025-10-12 18:08:10` | `YYYY-MM-DD HH:MM:SS` |
| `font_size` | 字型大小（像素） | `12` | `10`, `16`, `24` |
| `position` | 水印位置 | `bottom-left` | `top-left`, `top-right`, `bottom-left`, `bottom-right` |

#### 輸入範例

請輸入影片檔案名稱 (預設: input.mp4): recording.mp4
請輸出影片檔案名稱 (預設: output.mp4): tagged_recording.mp4
請輸入起始時間 (格式: YYYY-MM-DD HH:MM:SS) (預設: 2025-10-12 18:08:10): 2025-10-13 09:00:00
請輸入字型大小 (建議 8-72，預設 12): 16
請選擇字幕位置 (top-left, top-right, bottom-left, bottom-right，預設 bottom-left): top-right

### 4. 輸出結果

處理成功時會顯示：
✅ 影片處理成功！
📁 輸出檔案：/path/to/output.mp4
⏱ 處理時間戳範圍：2025-10-12 18:08:10 至 2025-10-12 18:09:10
🔤 使用字型大小：16
📍 字幕位置：top-right



- 時間格式：`YYYY/MM/DD HH:MM:SS`
- 水印位置依據 ASS 對齊規則
- 臨時 `.srt` 檔案會自動刪除

## 進階設定

### 自訂字型（可選）
修改 `add_timestamp.py` 中的 `font_path`：
font_path = "/path/to/your/font.ttf"

### 文字樣式（FFmpeg ASS）
可調整以下參數：
- `PrimaryColour`：`&HFFFFFF&`=白色，`&H0000FF&`=紅色
- `MarginV`：距離畫面邊緣的像素
- `Outline`：外框粗細

## 常見問題

| 錯誤 | 原因 | 解決方式 |
|------|------|----------|
| `FFmpeg 未找到` | FFmpeg 未安裝 | 執行 `brew install ffmpeg`（macOS）或 `choco install ffmpeg`（Windows） |
| `檔案不存在` | 檔名或路徑錯誤 | 確認檔案位於當前目錄 |
| `位置無效` | 輸入不支援 | 使用 `top-left`, `bottom-right` 等正確值 |
| `字型大小錯誤` | 非數字或超出範圍 | 輸入 8–72 之間的數字 |

## 授權

本專案採用 **Apache License 2.0**，詳見 [LICENSE](LICENSE) 檔案。

#### [喜歡的話歡迎給個打賞吧!](https://ganknow.com/yulin9527/tip)
#### 歡迎用 BTC 支援：  
#### [bc1px0u84lk50jugxzwrcu26h2gsd00ef78pqplrr7sv96qgt8fgnrqqur0x7e](https://blockstream.info/address/bc1px0u84lk50jugxzwrcu26h2gsd00ef78pqplrr7sv96qgt8fgnrqqur0x7e)
#### 掃描 QR Code 進行 BTC 捐贈：
![BTC Donate QR Code](https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=bitcoin:bc1px0u84lk50jugxzwrcu26h2gsd00ef78pqplrr7sv96qgt8fgnrqqur0x7e)

## 備註
若要在 windows 上使用可以找
[GoJustice 影片編輯助理](https://github.com/cacaplus/gojustice)
