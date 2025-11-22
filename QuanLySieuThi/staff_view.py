# File: staff_view.py
from tkinter import *
from tkinter import messagebox
import pandas as pd
import config
import data_manager

def open_staff_dashboard(root_login, username):
    win = Toplevel()
    win.title(f"Hệ Thống Quản Lý - Nhân viên bán hàng")
    win.geometry("800x600")
    win.configure(bg='#f0f0f0')

    Label(win, text=f"Xin chào {username} đến với giao diện Nhân viên", font=('Cambria', 18, 'bold'), fg='green').pack(pady=20)
    btn_frame = Frame(win, bg='#f0f0f0')
    btn_frame.pack(pady=30)

    def update_staff_info():
        u_win = Toplevel(win)
        u_win.title("Cập nhật thông tin nhân viên")
        u_win.geometry("500x550")
        
        df_nv = data_manager.load_csv(config.CSV_STAFF)
        nv_row = df_nv[df_nv["TenDangNhap"] == username]
        
        if nv_row.empty:
            nv_id = f"NV{len(df_nv)+1:03}"
            data = {"MaNV": nv_id, "TenDangNhap": username, "SoDienThoai": "", "CCCD": "", "DiaChi": "", "NgaySinh": ""}
            phone = cccd = addr = dob = ""
        else:
            row = nv_row.iloc[0]
            nv_id, phone, cccd, addr, dob = row["MaNV"], row.get("SoDienThoai",""), row.get("CCCD",""), row.get("DiaChi",""), row.get("NgaySinh","")

        Label(u_win, text=f"Mã NV: {nv_id}").pack()
        
        entries = {}
        fields = [("Mật khẩu mới", "MatKhau"), ("Số điện thoại", "SoDienThoai"), ("CCCD", "CCCD"), ("Địa chỉ", "DiaChi"), ("Ngày sinh", "NgaySinh")]
        
        for lbl, key in fields:
            Label(u_win, text=lbl).pack()
            e = Entry(u_win, width=35)
            if key != "MatKhau": e.insert(0, locals().get({
                "SoDienThoai": "phone", "CCCD": "cccd", "DiaChi": "addr", "NgaySinh": "dob"
            }[key]))
            e.pack(pady=5)
            entries[key] = e

        def save():
            df_n = data_manager.load_csv(config.CSV_STAFF)
            # Logic cập nhật/tạo mới vào CSV NhanVien (như code cũ)
            if df_n[df_n["TenDangNhap"] == username].empty:
                 new_r = pd.DataFrame([{"MaNV": nv_id, "TenDangNhap": username, "SoDienThoai": entries["SoDienThoai"].get(), "CCCD": entries["CCCD"].get(), "DiaChi": entries["DiaChi"].get(), "NgaySinh": entries["NgaySinh"].get()}])
                 df_n = pd.concat([df_n, new_r])
            else:
                for k in ["SoDienThoai", "CCCD", "DiaChi", "NgaySinh"]:
                    df_n.loc[df_n["TenDangNhap"] == username, k] = entries[k].get()
            data_manager.save_csv(df_n, config.CSV_STAFF)
            
            new_p = entries["MatKhau"].get().strip()
            if new_p:
                df_a = data_manager.load_csv(config.CSV_ACC)
                df_a.loc[df_a["TenDangNhap"] == username, "MatKhau"] = new_p
                data_manager.save_csv(df_a, config.CSV_ACC)
            
            messagebox.showinfo("Thành công", "Đã cập nhật!", parent=u_win)
            u_win.destroy()

        Button(u_win, text="Lưu thay đổi", command=save).pack(pady=20)

    Button(btn_frame, text='🖊️ Chấm Công', width=20, height=2, font=('Cambria', 12)).grid(row=0, column=0, padx=15, pady=10)
    Button(btn_frame, text='💳 Thanh Toán', width=20, height=2, font=('Cambria', 12)).grid(row=0, column=1, padx=15, pady=10)
    Button(btn_frame, text='📦 Xem Hàng Hoá', width=20, height=2, font=('Cambria', 12)).grid(row=1, column=1, padx=15, pady=10)
    Button(btn_frame, text='⚙️ Thay đổi thông tin', command=update_staff_info, width=20, height=2, font=('Cambria', 12)).grid(row=1, column=0, padx=15, pady=10)

    def logout():
        win.destroy()
        root_login.deiconify()

    Button(win, text='Đăng Xuất', command=logout, width=15).pack(side=BOTTOM, pady=30)