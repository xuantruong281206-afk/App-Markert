# File: config.py
import os

# --- Cấu hình đường dẫn CSV ---
# (Bạn sửa đường dẫn base_dir nếu cần chuyển sang máy khác)
BASE_DIR = "/Users/vuxuantruong/Documents/code/oop"
IMG_PATH = "/Users/vuxuantruong/Downloads/m.png"

CSV_ACC = os.path.join(BASE_DIR, "Taikhoan.csv")
CSV_CUS = os.path.join(BASE_DIR, "KhachHang.csv")
CSV_STAFF = os.path.join(BASE_DIR, "NhanVien.csv")
CSV_HISTORY = os.path.join(BASE_DIR, "LichSuDiem.csv")

HELP_LINK = 'https://docs.google.com/document/d/1IoizpBWvG78eF3vgWCGH8CZ0ZovLgAoGi67tmJg1bhw/edit?usp=sharing'