# File: admin_view.py
from tkinter import *
from tkinter import ttk, messagebox
import pandas as pd
import config
import data_manager

def open_admin_dashboard(root_login, username):
    win = Toplevel()
    win.title(f"Hệ Thống Quản Lý - Admin")
    win.geometry("800x600")
    win.configure(bg='#f0f0f0')

    Label(win, text=f"Xin chào {username} đến với giao diện Admin", font=('Cambria', 18, 'bold'), fg='green').pack(pady=20)
    btn_frame = Frame(win, bg='#f0f0f0')
    btn_frame.pack(pady=30)

    # --- LOGIC QUẢN LÝ NHÂN VIÊN (Giữ nguyên code logic của bạn) ---
    def open_staff_manager():
        s_win = Toplevel(win)
        s_win.title("Quản lý nhân viên")
        s_win.geometry("900x600")
        frame_tree = Frame(s_win); frame_tree.pack(pady=10, padx=10, fill=BOTH, expand=True)
        
        scroll_y = Scrollbar(frame_tree, orient=VERTICAL)
        scroll_x = Scrollbar(frame_tree, orient=HORIZONTAL)
        tree = ttk.Treeview(frame_tree, columns=("MaNV", "TenDangNhap", "MatKhau", "SoDienThoai", "CCCD", "DiaChi", "NgaySinh"), show='headings', yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_y.config(command=tree.yview); scroll_x.config(command=tree.xview)
        scroll_y.pack(side=RIGHT, fill=Y); scroll_x.pack(side=BOTTOM, fill=X)
        tree.pack(fill=BOTH, expand=True)

        cols = ["MaNV", "TenDangNhap", "MatKhau", "SoDienThoai", "CCCD", "DiaChi", "NgaySinh"]
        headers = ["Mã NV", "Tên ĐN", "Mật Khẩu", "SĐT", "CCCD", "Địa Chỉ", "Ngày Sinh"]
        for c, h in zip(cols, headers): tree.heading(c, text=h); tree.column(c, width=100)

        def load_data():
            for item in tree.get_children(): tree.delete(item)
            try:
                df_acc = data_manager.load_csv(config.CSV_ACC)
                df_staff = data_manager.load_csv(config.CSV_STAFF)
                merged = pd.merge(df_acc[df_acc['VaiTro'] == 'Nhân viên bán hàng'], df_staff, on="TenDangNhap", how="left")
                for _, row in merged.iterrows():
                    tree.insert("", END, values=[row.get(c, "") for c in cols])
            except Exception as e: messagebox.showerror("Lỗi", f"{e}", parent=s_win)

        def open_edit_staff_window(data, callback):
            edit_win = Toplevel(s_win); edit_win.title("Sửa thông tin")
            Label(edit_win, text=f"User: {data['TenDangNhap']}").pack()
            
            entries = {}
            for field in ['MatKhau', 'SoDienThoai', 'CCCD', 'DiaChi', 'NgaySinh']:
                Label(edit_win, text=field).pack()
                e = Entry(edit_win, width=30); e.insert(0, data[field]); e.pack()
                entries[field] = e
            
            def save():
                try:
                    df_acc = data_manager.load_csv(config.CSV_ACC)
                    df_acc.loc[df_acc['TenDangNhap'] == data['TenDangNhap'], 'MatKhau'] = entries['MatKhau'].get()
                    data_manager.save_csv(df_acc, config.CSV_ACC)
                    
                    df_st = data_manager.load_csv(config.CSV_STAFF)
                    if df_st[df_st['TenDangNhap'] == data['TenDangNhap']].empty:
                         new_row = pd.DataFrame([{"MaNV": f"NV{len(df_st)+1:03}", "TenDangNhap": data['TenDangNhap'], "SoDienThoai": entries['SoDienThoai'].get(), "CCCD": entries['CCCD'].get(), "DiaChi": entries['DiaChi'].get(), "NgaySinh": entries['NgaySinh'].get()}])
                         df_st = pd.concat([df_st, new_row], ignore_index=True)
                    else:
                        for f in ['SoDienThoai', 'CCCD', 'DiaChi', 'NgaySinh']:
                            df_st.loc[df_st['TenDangNhap'] == data['TenDangNhap'], f] = entries[f].get()
                    data_manager.save_csv(df_st, config.CSV_STAFF)
                    messagebox.showinfo("Xong", "Đã cập nhật!", parent=edit_win)
                    edit_win.destroy(); callback()
                except Exception as e: messagebox.showerror("Lỗi", f"{e}")
            Button(edit_win, text="Lưu", command=save).pack(pady=10)

        def delete_selected():
            sel = tree.focus()
            if not sel: return messagebox.showwarning("Chưa chọn", "Chọn 1 dòng để xóa", parent=s_win)
            user = tree.item(sel, 'values')[1]
            if messagebox.askyesno("Xóa", f"Xóa {user}?"):
                df_a = data_manager.load_csv(config.CSV_ACC)
                data_manager.save_csv(df_a[df_a["TenDangNhap"] != user], config.CSV_ACC)
                df_s = data_manager.load_csv(config.CSV_STAFF)
                data_manager.save_csv(df_s[df_s["TenDangNhap"] != user], config.CSV_STAFF)
                load_data()

        def on_edit():
            sel = tree.focus()
            if not sel: return messagebox.showwarning("Chưa chọn", "Chọn để sửa", parent=s_win)
            v = tree.item(sel, 'values')
            open_edit_staff_window(dict(zip(cols, v)), load_data)

        f_btn = Frame(s_win); f_btn.pack(pady=10)
        Button(f_btn, text="Tải lại", command=load_data).pack(side=LEFT)
        Button(f_btn, text="Sửa", command=on_edit).pack(side=LEFT)
        Button(f_btn, text="Xóa", command=delete_selected).pack(side=LEFT)
        load_data()

    # --- LOGIC QUẢN LÝ KHÁCH HÀNG (Tương tự logic cũ) ---
    def open_customer_manager():
        c_win = Toplevel(win); c_win.title("Quản lý khách hàng"); c_win.geometry("900x600")
        frame_tree = Frame(c_win); frame_tree.pack(fill=BOTH, expand=True)
        tree = ttk.Treeview(frame_tree, columns=("MaKH", "TenKH", "MatKhau", "SDT", "Diem", "DiaChi"), show='headings')
        tree.pack(fill=BOTH, expand=True)
        cols = ["MaKH", "TenKH", "MatKhau", "SDT", "Diem", "DiaChi"]
        headers = ["Mã KH", "Tên KH", "Mật Khẩu", "SĐT", "Điểm", "Địa Chỉ"]
        for c, h in zip(cols, headers): tree.heading(c, text=h); tree.column(c, width=100)

        def load_data():
            for i in tree.get_children(): tree.delete(i)
            df_a = data_manager.load_csv(config.CSV_ACC)
            df_c = data_manager.load_csv(config.CSV_CUS)
            merged = pd.merge(df_a[df_a['VaiTro'] == 'Khách Hàng'], df_c, left_on="TenDangNhap", right_on="TenKH", how="left").fillna("")
            for _, r in merged.iterrows():
                tree.insert("", END, values=(r.get("MaKH",""), r["TenDangNhap"], r["MatKhau"], r.get("SoDienThoai",""), r.get("DiemTichLuy",0), r.get("DiaChi","")))

        def delete_cus():
            sel = tree.focus()
            if not sel: return
            u = tree.item(sel, 'values')[1]
            if messagebox.askyesno("Xóa", f"Xóa {u}?"):
                df_a = data_manager.load_csv(config.CSV_ACC)
                data_manager.save_csv(df_a[df_a["TenDangNhap"] != u], config.CSV_ACC)
                df_c = data_manager.load_csv(config.CSV_CUS)
                data_manager.save_csv(df_c[df_c["TenKH"] != u], config.CSV_CUS)
                load_data()
        
        # (Bạn có thể thêm hàm Edit Customer vào đây tương tự Staff)
        Button(c_win, text="Tải lại", command=load_data).pack()
        Button(c_win, text="Xóa", command=delete_cus).pack()
        load_data()

    # --- NÚT BẤM ADMIN ---
    Button(btn_frame, text='👤 Quản Lý Tài Khoản Khách Hàng', command=open_customer_manager, width=25, height=2, font=('Cambria', 12)).grid(row=0, column=0, padx=15, pady=10)
    Button(btn_frame, text='📦 Quản Lý Hàng Hóa', width=25, height=2, font=('Cambria', 12)).grid(row=0, column=1, padx=15, pady=10)
    Button(btn_frame, text='📊 Quản lý doanh thu', width=25, height=2, font=('Cambria', 12)).grid(row=1, column=0, padx=15, pady=10)
    Button(btn_frame, text='⚙️ Quản lý nhân viên', command=open_staff_manager, width=25, height=2, font=('Cambria', 12)).grid(row=1, column=1, padx=15, pady=10)

    def logout():
        win.destroy()
        root_login.deiconify()

    Button(win, text='Đăng Xuất', command=logout, width=15).pack(side=BOTTOM, pady=30)