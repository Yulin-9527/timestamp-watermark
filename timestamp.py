import subprocess
import os
from datetime import datetime, timedelta
import math
import time
import json


def to_timecode(sec):
    """將秒數轉換為 SRT 字幕的時間碼格式 (HH:MM:SS,000)"""
    hours = math.floor(sec / 3600)
    minutes = math.floor((sec % 3600) / 60)
    seconds = sec % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},000"


def get_video_duration(input_file):
    """使用 ffprobe 獲取影片時長（秒）"""
    try:
        result = subprocess.run([
            'ffprobe',
            '-v', 'quiet',
            '-show_entries', 'format=duration',
            '-of', 'json',
            input_file
        ], capture_output=True, text=True, check=True)
        duration = float(json.loads(result.stdout)['format']['duration'])
        return math.ceil(duration)  # 向上取整確保覆蓋所有秒
    except Exception as e:
        print(f"錯誤：無法獲取影片時長 - {e}")
        return 60  # 預設 60 秒作為後備


def create_srt_file(start_time, duration, srt_file):
    """生成 SRT 字幕檔案，每秒一個時間戳"""
    with open(srt_file, 'w', encoding='utf-8') as f:
        current_time = start_time
        for sec in range(duration):
            time_str = current_time.strftime('%Y/%m/%d %H:%M:%S')
            f.write(f"{sec + 1}\n")
            f.write(f"{to_timecode(sec)} --> {to_timecode(sec + 1)}\n")
            f.write(f"{time_str}\n\n")
            current_time += timedelta(seconds=1)
    print(f"已生成 SRT 檔案：{srt_file}")


def get_user_input(prompt, default, validate_func=None):
    """
    獲取使用者輸入，可選驗證函數
    若輸入為空或驗證失敗，則返回預設值
    """
    try:
        user_input = input(f"{prompt} (預設: {default}): ").strip().lower()
        if not user_input:
            print(f"→ 使用預設值: {default}")
            return default
        
        # 執行格式驗證
        if validate_func:
            validated_value = validate_func(user_input)
            if validated_value is not None:
                return validated_value
            else:
                print(f"格式或數值錯誤，使用預設值: {default}")
                return default
        return user_input
    except KeyboardInterrupt:
        print("\n\n操作已取消")
        exit()
    except Exception as e:
        print(f"輸入處理錯誤: {e}，使用預設值")
        return default


def validate_datetime_format(dt_str):
    """驗證日期時間格式是否為 %Y-%m-%d %H:%M:%S"""
    try:
        datetime.strptime(dt_str, '%Y-%m-%d %H:%M:%S')
        return True
    except ValueError:
        return False


def validate_font_size(size_str):
    """驗證字型大小是否為有效正整數，範圍 8-72"""
    try:
        size = int(size_str)
        if 8 <= size <= 72:
            return size
        else:
            print("⚠️ 字型大小應介於 8 到 72 之間")
            return None
    except ValueError:
        print("⚠️ 請輸入有效數字")
        return None


def validate_position(pos_str):
    """驗證字幕位置：僅支援 top-left, top-right, bottom-left, bottom-right"""
    pos = pos_str.strip().lower()
    # 支援多種輸入方式
    if pos in ['top-left', 'tl', '1', '左上', '左上角']:
        return 'top-left'
    elif pos in ['top-right', 'tr', '2', '右上', '右上角']:
        return 'top-right'
    elif pos in ['bottom-left', 'bl', '3', '左下', '左下角']:
        return 'bottom-left'
    elif pos in ['bottom-right', 'br', '4', '右下', '右下角']:
        return 'bottom-right'
    else:
        print("⚠️ 位置請輸入 '1':'top-left'（左上）、'2':'top-right'（右上）、'3':'bottom-left'（左下）或 '4':'bottom-right'（右下）")
        return None


def get_alignment_value(position):
    """根據位置返回對應的 Alignment 值（ASS 標準）"""
    # 參考：https://blog.csdn.net/jerrylin07/article/details/113097372
    # 1=左下, 3=右下, 5=左上, 7=右上
    mapping = {
        'top-left': 5,      # ↖ 左上
        'top-right': 7,     # ↗ 右上
        'bottom-left': 1,   # ↙ 左下
        'bottom-right': 3   # ↘ 右下
    }
    return mapping.get(position, 1)  # 預設左下


def add_precise_timestamp_watermark(input_file, output_file, start_datetime_str, font_path=None, font_size=12, position='bottom-left'):
    """在指定角落添加每秒更新的時間戳水印"""
    
    if not os.path.exists(input_file):
        print(f"錯誤：輸入檔案不存在：{input_file}")
        return

    # 解析起始時間
    try:
        start_time = datetime.strptime(start_datetime_str, '%Y-%m-%d %H:%M:%S')
    except ValueError:
        print(f"錯誤：起始時間格式不正確，應為 YYYY-MM-DD HH:MM:SS")
        return

    # 獲取影片時長
    duration = get_video_duration(input_file)
    print(f"影片時長：{duration} 秒")
    
    # 生成臨時 SRT 檔案
    srt_file = f"temp_{int(time.time())}.srt"
    create_srt_file(start_time, duration, srt_file)
    
    # 取得對齊值
    alignment = get_alignment_value(position)
    
    # 設置字型參數（包含位置對齊）
    font_style = f":force_style='Fontsize={font_size},PrimaryColour=&HFFFFFF&,BorderStyle=1,Outline=1,Shadow=0,Alignment={alignment},MarginV=10'"
    if font_path:
        font_style = font_style.replace("Fontsize=", f"FontName={font_path},Fontsize=")

    # FFmpeg 指令
    command = [
        'ffmpeg',
        '-i', input_file,
        '-vf', f"subtitles={srt_file}{font_style}",
        '-c:v', 'libx264',
        '-c:a', 'copy',
        '-y',
        output_file
    ]

    print(f"FFmpeg 命令：{' '.join(command)}")

    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        # 輸出成功提示
        print("\n✅ 影片處理成功！")
        print(f"📁 輸出檔案：{os.path.abspath(output_file)}")
        print(f"⏱ 處理時間戳範圍：{start_datetime_str} 至 {start_time + timedelta(seconds=duration)}")
        print(f"🔤 使用字型大小：{font_size}")
        print(f"📍 字幕位置：{position}")
    except subprocess.CalledProcessError as e:
        print(f"❌ FFmpeg 錯誤：{e.stderr}")
        raise
    except FileNotFoundError:
        print("❌ 錯誤：未找到 FFmpeg，請確保已安裝並加入系統路徑")
        raise
    finally:
        # 清理 SRT 檔案
        try:
            os.remove(srt_file)
            print(f"🗑 已刪除臨時 SRT 檔案：{srt_file}")
        except Exception as e:
            print(f"⚠️ 錯誤：無法刪除 SRT 檔案 - {e}")


# === 使用者互動輸入 ===
if __name__ == "__main__":
    input_file = get_user_input(
        "請輸入影片檔案名稱",
        "input.mp4"
    )
    
    output_file = get_user_input(
        "請輸出影片檔案名稱",
        "output.mp4"
    )
    
    start_datetime_str = get_user_input(
        "請輸入起始時間 (格式: YYYY-MM-DD HH:MM:SS)",
        "2025-10-12 18:08:10",
        validate_datetime_format
    )
    
    font_size = get_user_input(
        "請輸入字型大小 (建議 8-72，預設 12)",
        12,
        validate_font_size
    )
    
    position = get_user_input(
        "請選擇字幕位置 (1:top-left, 2:top-right, 3:bottom-left, 4:bottom-right，預設 bottom-left)",
        "bottom-left",
        validate_position
    )
    
    font_path = None  # 可擴充為使用者輸入字型路徑
    
    
    add_precise_timestamp_watermark(input_file, output_file, start_datetime_str, font_path, font_size, position)
