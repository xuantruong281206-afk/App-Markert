# File: main.py
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import webbrowser
import pandas as pd

# Import các file module
import config
import data_manager
import admin_view
import staff_view
import customer_view

# Khởi tạo dữ liệu ngay khi chạy
data_manager.init_files()

root = Tk()
root.title('Quản Lý Siêu Thị - Đăng Nhập')
root.geometry('800x600')
root.configure(bg='lightgray')

Label(root, text='APP SUPER MARKET', fg='black', font=('Cambria', 16, 'bold'), width=30, bg='lightgray').pack(pady=10)

try:
    img = Image.open(config.IMG_PATH)
    img = img.resize((250, 180))
    photo = ImageTk.PhotoImage(img)
    Label(root, image=photo, bg='lightgray').pack(pady=10)
except:
    Label(root, text="(Không tải được ảnh)", bg='lightgray').pack()

listbox = Listbox(root, width=60, height=5)
listbox.pack(padx=10, pady=10)

form_frame = Frame(root, bg='lightgray'); form_frame.pack(pady=10)
Label(form_frame, text='Tên đăng nhập:', bg='lightgray').grid(row=1, column=0, sticky=E, padx=5, pady=5)
entry_name = Entry(form_frame, width=30); entry_name.grid(row=1, column=1, pady=5)
Label(form_frame, text='Mật khẩu:', bg='lightgray').grid(row=2, column=0, sticky=E, padx=5, pady=5)
entry_pass = Entry(form_frame, width=30, show='*'); entry_pass.grid(row=2, column=1, pady=5)

def open_help():
    webbrowser.open(config.HELP_LINK)

def create_account():
    new_win = Toplevel(root); new_win.title("Tạo tài khoản"); new_win.geometry("400x300")
    Label(new_win, text="Tên đăng nhập:").grid(row=1, column=0, padx=10, pady=10)
    e_n = Entry(new_win, width=30); e_n.grid(row=1, column=1)
    Label(new_win, text="Mật khẩu:").grid(row=2, column=0, padx=10, pady=10)
    e_p = Entry(new_win, width=30, show="*"); e_p.grid(row=2, column=1)
    Label(new_win, text="Vai trò:").grid(row=3, column=0, padx=10, pady=10)
    r_var = StringVar(value="Khách Hàng"); OptionMenu(new_win, r_var, "Admin", "Nhân viên bán hàng", "Khách Hàng").grid(row=3, column=1)

    def save():
        n, p, r = e_n.get().strip(), e_p.get().strip(), r_var.get().strip()
        if not n or not p: return messagebox.showwarning("Thiếu", "Nhập đủ!", parent=new_win)
        df = data_manager.load_csv(config.CSV_ACC)
        if not df[df['TenDangNhap'] == n].empty: return messagebox.showerror("Trùng", "Đã tồn tại!", parent=new_win)
        
        df = pd.concat([df, pd.DataFrame([[n, p, r]], columns=["TenDangNhap", "MatKhau", "VaiTro"])], ignore_index=True)
        data_manager.save_csv(df, config.CSV_ACC)
        listbox.insert(END, f"✅ Tạo thành công: {n}")
        
        # Đồng bộ (Logic cũ)
        if r == "Khách Hàng":
            df_c = data_manager.load_csv(config.CSV_CUS)
            if df_c[df_c["TenKH"] == n].empty:
                new_id = f"KH{len(df_c)+1:03}"
                df_c = pd.concat([df_c, pd.DataFrame([[new_id, n, "Chưa cập nhật", 0, "Chưa cập nhật"]], columns=["MaKH", "TenKH", "SoDienThoai", "DiemTichLuy", "DiaChi"])], ignore_index=True)
                data_manager.save_csv(df_c, config.CSV_CUS)
        
        if r == "Nhân viên bán hàng":
            df_s = data_manager.load_csv(config.CSV_STAFF)
            if df_s[df_s["TenDangNhap"] == n].empty:
                new_id = f"NV{len(df_s)+1:03}"
                df_s = pd.concat([df_s, pd.DataFrame([[new_id, n, "", "", "", ""]], columns=["MaNV", "TenDangNhap", "SoDienThoai", "CCCD", "DiaChi", "NgaySinh"])], ignore_index=True)
                data_manager.save_csv(df_s, config.CSV_STAFF)
        new_win.destroy()

    Button(new_win, text="Lưu", command=save).grid(row=4, column=1, pady=20)

def login():
    name = entry_name.get().strip()
    pwd = entry_pass.get().strip()
    if not name or not pwd: return listbox.insert(END, "⚠️ Nhập đầy đủ!")

    df = data_manager.load_csv(config.CSV_ACC)
    user = df[(df['TenDangNhap'] == name) & (df['MatKhau'] == pwd)]

    if not user.empty:
        role = user.iloc[0]['VaiTro']
        listbox.insert(END, f"✅ Thành công: {name} ({role})")
        root.withdraw()
        
        # Điều hướng sang file tương ứng
        if role == "Admin":
            admin_view.open_admin_dashboard(root, name)
        elif role == "Nhân viên bán hàng":
            staff_view.open_staff_dashboard(root, name)
        elif role == "Khách Hàng":
            customer_view.open_customer_dashboard(root, name)
    else:
        listbox.insert(END, "❌ Sai thông tin!")

btn_f = Frame(root, bg='lightgray'); btn_f.pack(pady=15)
Button(btn_f, text='Đăng Nhập', command=login, width=12).pack(side=LEFT, padx=5)
Button(btn_f, text='Thoát', command=root.quit, width=12).pack(side=LEFT, padx=5)
Button(btn_f, text='Quên Mật Khẩu', width=15).pack(side=LEFT, padx=5)
Button(btn_f, text='Trợ Giúp', command=open_help, width=12).pack(side=LEFT, padx=5)
Button(btn_f, text='Tạo Tài Khoản', command=create_account, width=15).pack(side=LEFT, padx=5)

root.mainloop()