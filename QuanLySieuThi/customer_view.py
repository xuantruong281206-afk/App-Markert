# File: customer_view.py
from tkinter import *
from tkinter import messagebox
import pandas as pd
import datetime
import random
import config
import data_manager

def open_customer_dashboard(root_login, username):
    win = Toplevel()
    win.title(f"Hệ Thống Quản Lý - Khách Hàng")
    win.geometry("800x600")
    win.configure(bg='white')

    # Logic lấy dữ liệu (như code cũ)
    df_cus = data_manager.load_csv(config.CSV_CUS)
    cus_row = df_cus[df_cus["TenKH"] == username]

    if cus_row.empty:
        new_id = f"KH{len(df_cus)+1:03}"
        new_row = pd.DataFrame([{"MaKH": new_id, "TenKH": username, "SoDienThoai": "Chưa cập nhật", "DiemTichLuy": 0, "DiaChi": "Chưa cập nhật"}])
        df_cus = pd.concat([df_cus, new_row], ignore_index=True)
        data_manager.save_csv(df_cus, config.CSV_CUS)
        cus_id, points, phone, address = new_id, 0, "Chưa cập nhật", "Chưa cập nhật"
    else:
        r = cus_row.iloc[0]
        cus_id, points, phone, address = r["MaKH"], int(float(r["DiemTichLuy"])), r["SoDienThoai"], r["DiaChi"]

    Label(win, text=f"Xin chào {username}", font=('Cambria', 18, 'bold'), fg='green', bg='white').pack(pady=20)
    Label(win, text="💎 THÔNG TIN KHÁCH HÀNG", font=('Cambria', 15, 'bold'), bg='white', fg='blue').pack(pady=15)
    
    info_f = Frame(win, bg='white'); info_f.pack()
    Label(info_f, text=f"Mã KH: {cus_id}", bg='white').pack()
    Label(info_f, text=f"SĐT: {phone}", bg='white').pack()
    Label(info_f, text=f"Địa chỉ: {address}", bg='white').pack()
    lbl_points = Label(win, text=f"⭐ Điểm hiện có: {points}", font=('Cambria', 14, 'bold'), fg='green', bg='white')
    lbl_points.pack(pady=20)

    def update_info():
        u_win = Toplevel(win); u_win.title("Cập nhật"); u_win.geometry("400x400")
        Label(u_win, text="Mật khẩu mới").pack(); e_p = Entry(u_win, show="*"); e_p.pack()
        Label(u_win, text="SĐT").pack(); e_ph = Entry(u_win); e_ph.insert(0, phone); e_ph.pack()
        Label(u_win, text="Địa chỉ").pack(); e_ad = Entry(u_win); e_ad.insert(0, address); e_ad.pack()
        
        def save():
            nonlocal phone, address
            df_c = data_manager.load_csv(config.CSV_CUS)
            df_c.loc[df_c["TenKH"] == username, "SoDienThoai"] = e_ph.get()
            df_c.loc[df_c["TenKH"] == username, "DiaChi"] = e_ad.get()
            data_manager.save_csv(df_c, config.CSV_CUS)
            
            if e_p.get().strip():
                df_a = data_manager.load_csv(config.CSV_ACC)
                df_a.loc[df_a["TenDangNhap"] == username, "MatKhau"] = e_p.get()
                data_manager.save_csv(df_a, config.CSV_ACC)
            
            phone, address = e_ph.get(), e_ad.get()
            messagebox.showinfo("Xong", "Cập nhật thành công!", parent=u_win)
            u_win.destroy()
        Button(u_win, text="Lưu", command=save).pack(pady=20)

    def show_history():
        h_win = Toplevel(win); h_win.title("Lịch sử"); h_win.geometry("650x450")
        df_h = data_manager.load_csv(config.CSV_HISTORY)
        user_h = df_h[df_h["MaKH"] == cus_id]
        
        frame = Frame(h_win); frame.pack(fill=BOTH, expand=True, padx=10)
        if user_h.empty: Label(frame, text="Chưa có lịch sử").pack()
        else:
            for _, r in user_h.iterrows():
                Label(frame, text=f"{r['ThoiGian']} | {r['HanhDong']} | {r['SoDiem']}").pack(anchor='w')

    def redeem_voucher():
        v_win = Toplevel(win); v_win.title("Đổi Voucher"); v_win.geometry("500x400")
        Label(v_win, text="Chọn voucher:").pack(pady=10)
        opts = [{"pts": 50, "val": 50000}, {"pts": 100, "val": 100000}, {"pts": 200, "val": 200000}]
        var = IntVar(value=-1)
        for i, o in enumerate(opts):
            Radiobutton(v_win, text=f"{o['pts']} điểm = {o['val']}đ", variable=var, value=i).pack(anchor='w', padx=50)
        
        def confirm():
            nonlocal points
            idx = var.get()
            if idx == -1: return
            needed = opts[idx]["pts"]
            if points < needed: return messagebox.showwarning("Thiếu điểm", "Không đủ điểm!")
            
            points -= needed
            lbl_points.config(text=f"⭐ Điểm hiện có: {points}")
            
            df_c = data_manager.load_csv(config.CSV_CUS)
            df_c.loc[df_c["TenKH"] == username, "DiemTichLuy"] = points
            data_manager.save_csv(df_c, config.CSV_CUS)
            
            # Lưu lịch sử
            df_h = data_manager.load_csv(config.CSV_HISTORY)
            new_h = pd.DataFrame([{"MaKH": cus_id, "HanhDong": f"Đổi voucher {opts[idx]['val']}", "SoDiem": f"-{needed}", "ThoiGian": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), "MaVoucher": f"VC{random.randint(10000,99999)}"}])
            df_h = pd.concat([df_h, new_h], ignore_index=True)
            data_manager.save_csv(df_h, config.CSV_HISTORY)
            
            messagebox.showinfo("Thành công", f"Mã Voucher: {new_h.iloc[0]['MaVoucher']}", parent=v_win)
            v_win.destroy()
        Button(v_win, text="Đổi", command=confirm).pack(pady=20)

    btn_f = Frame(win, bg='white'); btn_f.pack(pady=30)
    Button(btn_f, text='🧾 Lịch sử', command=show_history, width=18, height=2).grid(row=0, column=0, padx=10)
    Button(btn_f, text='🎁 Đổi Voucher', command=redeem_voucher, width=18, height=2).grid(row=0, column=1, padx=10)
    Button(btn_f, text='📝 Cập nhật', command=update_info, width=20, height=2).grid(row=1, column=0, columnspan=2, pady=10)

    def logout():
        win.destroy()
        root_login.deiconify()

    Button(win, text='Đăng Xuất', command=logout, width=15).pack(side=BOTTOM, pady=30)