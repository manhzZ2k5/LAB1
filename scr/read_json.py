
import json
import glob
import os

DATA_DIR = "../tiki_data"
GLOB_PATTERN = os.path.join(DATA_DIR, "*.json")

def load_all_data():
    data_list = []
    files = sorted(glob.glob(GLOB_PATTERN))
    if not files:
        print("❌ Không tìm thấy file JSON trong thư mục:", DATA_DIR)
        return []

    print(f"🔎 Tìm thấy {len(files)} file. Đang đọc toàn bộ dữ liệu...")
    for file_path in files:
        with open(file_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)   # mỗi file là list[dict]
                if isinstance(data, list):
                    data_list.extend(data)
                else:
                    print(f"⚠️ File {file_path} không phải list JSON, bỏ qua.")
            except Exception as e:
                print(f"❌ Lỗi khi đọc {file_path}: {e}")

    print(f"✅ Đọc xong. Tổng số record trong data_list = {len(data_list)}")
    return data_list

# chạy thử riêng
if __name__ == "__main__":
    data_list = load_all_data()
    # In thử 1 record đầu tiên cho chắc
    if data_list:
        print("Ví dụ record đầu tiên:", data_list[0])
