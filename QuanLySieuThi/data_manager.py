# File: data_manager.py
import pandas as pd
import os
import config

def init_files():
    """Khởi tạo các file CSV nếu chưa tồn tại (Logic cũ của bạn)"""
    # File Tài Khoản
    if not os.path.exists(config.CSV_ACC):
        df_init = pd.DataFrame(columns=["TenDangNhap", "MatKhau", "VaiTro"])
        df_init.to_csv(config.CSV_ACC, index=False)

    # File Khách Hàng
    if not os.path.exists(config.CSV_CUS):
        df_cus = pd.DataFrame(columns=["MaKH", "TenKH", "SoDienThoai", "DiemTichLuy", "DiaChi"])
        df_cus.to_csv(config.CSV_CUS, index=False)
    else:
        df_cus_check = pd.read_csv(config.CSV_CUS, dtype=str).fillna("")
        if "DiaChi" not in df_cus_check.columns:
            df_cus_check["DiaChi"] = "Chưa cập nhật"
            df_cus_check.to_csv(config.CSV_CUS, index=False)

    # File Nhân Viên
    if not os.path.exists(config.CSV_STAFF):
        pd.DataFrame(columns=["MaNV", "TenDangNhap", "SoDienThoai", "CCCD", "DiaChi", "NgaySinh"]).to_csv(config.CSV_STAFF, index=False)
    else:
        df_staff_check = pd.read_csv(config.CSV_STAFF, dtype=str).fillna("")
        if "NgaySinh" not in df_staff_check.columns:
            df_staff_check["NgaySinh"] = ""
            df_staff_check.to_csv(config.CSV_STAFF, index=False)
            
    # File Lịch Sử (Thêm vào đây để quản lý chung)
    if not os.path.exists(config.CSV_HISTORY):
        pd.DataFrame(columns=["MaKH", "HanhDong", "SoDiem", "ThoiGian", "MaVoucher"]).to_csv(config.CSV_HISTORY, index=False)
    else:
        df_his_check = pd.read_csv(config.CSV_HISTORY, dtype=str).fillna("")
        if "MaVoucher" not in df_his_check.columns:
            df_his_check["MaVoucher"] = ""
            df_his_check.to_csv(config.CSV_HISTORY, index=False)

def load_csv(path):
    try:
        return pd.read_csv(path, dtype=str).fillna("")
    except:
        return pd.DataFrame()

def save_csv(df, path):
    df.to_csv(path, index=False)