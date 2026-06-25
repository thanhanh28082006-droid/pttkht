import sys
import os
import time
import random  # THÊM THƯ VIỆN RANDOM ĐỂ TẠO OTP ĐỘNG
import re
import mysql.connector
from tkinter import *
from tkinter import messagebox


class MainLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("UTH Library - Đăng Nhập")
        self.root.geometry("1000x600+250+80")

        # =====================================================
        # BẢNG MÀU MỚI (CHUẨN THEO ẢNH THIẾT KẾ)
        # =====================================================
        self.bg_overlay = "#2B6CB0"
        self.bg_card = "#FFFFFF"
        self.text_main = "#111827"
        self.text_sub = "#6B7280"
        self.color_primary = "#1B64F2"
        self.color_success = "#057A55"
        self.color_border = "#E5E7EB"

        self.saved_sdt = ""  # Lưu tạm SĐT khi đăng ký
        self.current_otp = "" # BIẾN LƯU OTP NGẪU NHIÊN

        self.root.config(bg=self.bg_overlay)
        self.root.resizable(False, False)

        self.build_ui()

    # ==========================================================
    # DATABASE & HASH
    # ==========================================================
    def db_connect(self):
        try:
            return mysql.connector.connect(host="localhost", user="root", password="", database="ltud")
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", f"Không thể kết nối MySQL\n\n{e}")
            return None

    def hash_password(self, password):
        return password

    # ==========================================================
    # BUILD UI
    # ==========================================================
    def build_ui(self):
        self.login_frame = Frame(self.root, bg=self.bg_card, width=420, height=520)
        self.register_frame = Frame(self.root, bg=self.bg_card, width=420, height=580)
        self.forgot_frame = Frame(self.root, bg=self.bg_card, width=420, height=450)

        self.login_frame.pack_propagate(False)
        self.register_frame.pack_propagate(False)
        self.forgot_frame.pack_propagate(False)

        self.build_login()
        self.build_register()
        self.build_forgot()

        self.show_login()

    def show_frame(self, frame_to_show):
        self.login_frame.place_forget()
        self.register_frame.place_forget()
        self.forgot_frame.place_forget()
        frame_to_show.place(relx=0.5, rely=0.5, anchor=CENTER)

    def show_login(self):
        self.show_frame(self.login_frame)

    def show_register(self):
        self.show_reg_step1()  # Reset lại form đăng ký về bước 1
        self.show_frame(self.register_frame)

    def show_forgot(self):
        self.show_frame(self.forgot_frame)

    # ==========================================================
    # HÀM HỖ TRỢ LÀM ĐẸP Ô NHẬP LIỆU
    # ==========================================================
    def create_input_field(self, parent, icon_left, placeholder, is_password=False):
        f_border = Frame(parent, bg=self.bg_card, highlightbackground=self.color_border, highlightthickness=1)
        Label(f_border, text=icon_left, bg=self.bg_card, fg=self.text_sub, font=("Segoe UI", 12)).pack(side=LEFT,
                                                                                                       padx=(10, 5))

        entry = Entry(f_border, font=("Segoe UI", 11), bg=self.bg_card, bd=0, fg=self.text_main)
        entry.pack(side=LEFT, fill=BOTH, expand=True, ipady=8)

        entry.insert(0, placeholder)
        entry.config(fg=self.text_sub)

        def on_focus_in(e):
            if entry.get() == placeholder:
                entry.delete(0, END)
                entry.config(fg=self.text_main)
                if is_password: entry.config(show="•")

        def on_focus_out(e):
            if entry.get() == "":
                if is_password: entry.config(show="")
                entry.insert(0, placeholder)
                entry.config(fg=self.text_sub)

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

        if is_password:
            btn_eye = Button(f_border, text="👁", bg=self.bg_card, fg=self.text_sub, bd=0, font=("Segoe UI", 12),
                             cursor="hand2", activebackground=self.bg_card)
            btn_eye.pack(side=RIGHT, padx=(0, 10))

            def toggle_password():
                if entry.cget("show") == "•":
                    entry.config(show="")
                    btn_eye.config(text="🙈")
                else:
                    if entry.get() != placeholder: entry.config(show="•")
                    btn_eye.config(text="👁")

            btn_eye.config(command=toggle_password)

        return f_border, entry

    def create_logo(self, parent):
        f_logo = Frame(parent, bg=self.bg_card)
        f_logo.pack(pady=(30, 10))
        Label(f_logo, text="📖", font=("Segoe UI", 24), fg=self.text_main, bg=self.bg_card).pack(side=LEFT, padx=5)
        f_text = Frame(f_logo, bg=self.bg_card)
        f_text.pack(side=LEFT)
        Label(f_text, text="UTH", font=("Segoe UI", 20, "bold"), fg=self.text_main, bg=self.bg_card, pady=0).pack(
            anchor=W)
        Label(f_text, text="L I B R A R Y", font=("Segoe UI", 8, "bold"), fg=self.color_primary, bg=self.bg_card).pack(
            anchor=W)

    # ==========================================================
    # LOGIN UI
    # ==========================================================
    def build_login(self):
        self.create_logo(self.login_frame)
        Label(self.login_frame, text="Đăng Nhập", font=("Segoe UI", 18, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(pady=(0, 25))

        f_form = Frame(self.login_frame, bg=self.bg_card)
        f_form.pack(fill=X, padx=40)

        Label(f_form, text="Tài Khoản", font=("Segoe UI", 9, "bold"), bg=self.bg_card, fg=self.text_main).pack(anchor=W,
                                                                                                               pady=(0,
                                                                                                                     5))
        f_user, self.login_user = self.create_input_field(f_form, "👤", "Nhập mã người dùng, SĐT, hoặc Email...")
        f_user.pack(fill=X, pady=(0, 15))

        Label(f_form, text="Mật khẩu", font=("Segoe UI", 9, "bold"), bg=self.bg_card, fg=self.text_main).pack(anchor=W,
                                                                                                              pady=(0,
                                                                                                                    5))
        f_pass, self.login_pass = self.create_input_field(f_form, "🔒", "Nhập mật khẩu...", is_password=True)
        f_pass.pack(fill=X, pady=(0, 10))

        f_options = Frame(f_form, bg=self.bg_card)
        f_options.pack(fill=X, pady=(5, 20))
        Checkbutton(f_options, text="Ghi nhớ đăng nhập", bg=self.bg_card, fg=self.text_main, font=("Segoe UI", 9),
                    activebackground=self.bg_card).pack(side=LEFT)
        Button(f_options, text="Quên mật khẩu?", command=self.show_forgot, bg=self.bg_card, fg=self.color_primary,
               font=("Segoe UI", 9, "bold"), bd=0, cursor="hand2", activebackground=self.bg_card).pack(side=RIGHT)

        Button(f_form, text="Đăng Nhập", command=self.login, font=("Segoe UI", 12, "bold"), bg=self.color_primary,
               fg="white", bd=0, pady=10, cursor="hand2").pack(fill=X, pady=(0, 15))

        f_reg = Frame(f_form, bg=self.bg_card)
        f_reg.pack()
        Label(f_reg, text="Chưa có tài khoản?", bg=self.bg_card, fg=self.text_main, font=("Segoe UI", 9)).pack(
            side=LEFT)
        Button(f_reg, text="Đăng ký ngay", command=self.show_register, bg=self.bg_card, fg=self.color_primary,
               font=("Segoe UI", 9, "bold"), bd=0, cursor="hand2", activebackground=self.bg_card).pack(side=LEFT)

    # ==========================================================
    # REGISTER UI (LUỒNG 3 BƯỚC ĐỘNG CHUẨN UC-01)
    # ==========================================================
    def build_register(self):
        self.create_logo(self.register_frame)
        Label(self.register_frame, text="Đăng Ký Tài Khoản", font=("Segoe UI", 18, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(pady=(0, 10))

        # Container rỗng để nhúng các bước
        self.reg_container = Frame(self.register_frame, bg=self.bg_card)
        self.reg_container.pack(fill=BOTH, expand=True, padx=40)

    # Bước 1: Yêu cầu Số điện thoại
    def show_reg_step1(self):
        for widget in self.reg_container.winfo_children(): widget.destroy()

        Label(self.reg_container, text="Xác thực Số điện thoại", font=("Segoe UI", 10, "italic"),
              bg=self.bg_card, fg=self.color_primary).pack(anchor=W, pady=(0, 10))

        Label(self.reg_container, text="Số điện thoại", font=("Segoe UI", 9, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(anchor=W, pady=(0, 2))
        f_sdt, self.reg_sdt = self.create_input_field(self.reg_container, "📱", "Nhập Số điện thoại của bạn...")
        f_sdt.pack(fill=X, pady=(0, 15))

        Button(self.reg_container, text="Gửi mã OTP", command=self.gui_otp_mock, font=("Segoe UI", 11, "bold"),
               bg=self.color_primary, fg="white", bd=0, pady=8, cursor="hand2").pack(fill=X)
        Button(self.reg_container, text="← Quay lại đăng nhập", command=self.show_login, bg=self.bg_card,
               fg=self.text_sub, font=("Segoe UI", 9, "underline"), bd=0, cursor="hand2").pack(pady=15)

    def gui_otp_mock(self):
        sdt = self.reg_sdt.get().strip()
        if sdt == "Nhập Số điện thoại của bạn..." or not sdt.isdigit() or len(sdt) < 9:
            return messagebox.showerror("Lỗi", "Vui lòng nhập số điện thoại hợp lệ!")

        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM DOC_GIA WHERE SDT=%s", (sdt,))
            if cur.fetchone():
                conn.close()
                return messagebox.showerror("Lỗi", "Số điện thoại này đã được đăng ký trong hệ thống!")
            conn.close()

        self.saved_sdt = sdt
        # TẠO OTP NGẪU NHIÊN ĐỂ SỬA LỖI LOGIC
        self.current_otp = str(random.randint(100000, 999999))
        messagebox.showinfo("Hệ Thống Giả Lập SMS", f"Mã OTP của bạn là: {self.current_otp}\n\n(Tuyệt đối không chia sẻ mã này)")
        self.show_reg_step2()

    # Bước 2: Yêu cầu nhập OTP
    def show_reg_step2(self):
        for widget in self.reg_container.winfo_children(): widget.destroy()

        Label(self.reg_container, text=f"Mã OTP đã gửi đến: {self.saved_sdt}", font=("Segoe UI", 9, "italic"),
              bg=self.bg_card, fg=self.color_success).pack(anchor=W, pady=(0, 10))

        Label(self.reg_container, text="Nhập mã OTP", font=("Segoe UI", 9, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(anchor=W, pady=(0, 2))
        f_otp, self.reg_otp = self.create_input_field(self.reg_container, "🔐", "Nhập mã 6 số...")
        f_otp.pack(fill=X, pady=(0, 15))

        Button(self.reg_container, text="Xác nhận OTP", command=self.xac_nhan_otp, font=("Segoe UI", 11, "bold"),
               bg=self.color_success, fg="white", bd=0, pady=8, cursor="hand2").pack(fill=X)
        Button(self.reg_container, text="← Nhập lại Số điện thoại", command=self.show_reg_step1, bg=self.bg_card,
               fg=self.text_sub, font=("Segoe UI", 9, "underline"), bd=0, cursor="hand2").pack(pady=15)

    def xac_nhan_otp(self):
        otp = self.reg_otp.get().strip()
        # SO SÁNH VỚI OTP VỪA TẠO THAY VÌ FIX CỨNG "123456"
        if otp != self.current_otp:
            return messagebox.showerror("Lỗi", "Mã OTP không chính xác!")
        self.show_reg_step3()

    # Bước 3: Hoàn thiện hồ sơ
    def show_reg_step3(self):
        for widget in self.reg_container.winfo_children(): widget.destroy()

        Label(self.reg_container, text="Bước 2: Hoàn thiện hồ sơ cá nhân", font=("Segoe UI", 10, "italic"),
              bg=self.bg_card, fg=self.color_primary).pack(anchor=W, pady=(0, 10))

        def add_simple_field(label_text, is_pass=False):
            Label(self.reg_container, text=label_text, font=("Segoe UI", 9, "bold"), bg=self.bg_card,
                  fg=self.text_main).pack(anchor=W, pady=(0, 2))
            ent = Entry(self.reg_container, font=("Segoe UI", 11), bg=self.bg_card,
                        highlightbackground=self.color_border, highlightthickness=1)
            if is_pass: ent.config(show="•")
            ent.pack(fill=X, ipady=5, pady=(0, 10))
            return ent

        self.reg_mssv = add_simple_field("Mã số sinh viên (MSSV):")
        self.reg_hoten = add_simple_field("Họ và Tên:")
        self.reg_pass = add_simple_field("Mật khẩu:", is_pass=True)

        self.var_terms = IntVar()
        Checkbutton(self.reg_container, text="Đồng ý với điều khoản dịch vụ", variable=self.var_terms, bg=self.bg_card,
                    font=("Segoe UI", 9)).pack(anchor=W, pady=(0, 10))

        Button(self.reg_container, text="Hoàn tất Đăng Ký", command=self.register_final, font=("Segoe UI", 12, "bold"),
               bg=self.color_primary, fg="white", bd=0, pady=8, cursor="hand2").pack(fill=X)

    def register_final(self):
        if self.var_terms.get() == 0: return messagebox.showwarning("Cảnh báo", "Bạn phải đồng ý điều khoản!")
        mssv = self.reg_mssv.get().strip()
        hoten = self.reg_hoten.get().strip()
        password = self.reg_pass.get().strip()
        sdt = self.saved_sdt

        if not all([mssv, hoten, password]): return messagebox.showerror("Lỗi", "Không được để trống!")

        conn = self.db_connect()
        if not conn: return
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM DOC_GIA WHERE MaDinhDanh=%s", (mssv,))
            if cur.fetchone(): return messagebox.showerror("Lỗi", "MSSV đã tồn tại!")

            tach = hoten.split()
            ho = tach[0]
            ten = " ".join(tach[1:]) if len(tach) > 1 else ""
            hashed = self.hash_password(password)

            cur.execute(
                "INSERT INTO DOC_GIA (MaDinhDanh, Ho, Ten, Email, SDT, MatKhau, TrangThai) VALUES (%s,%s,%s,'',%s,%s,'Hoạt động')",
                (mssv, ho, ten, sdt, hashed))
            conn.commit()
            messagebox.showinfo("Thành công", "Đăng ký tài khoản thành công!\nVui lòng đăng nhập.")
            self.show_login()
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", str(e))
        finally:
            conn.close()

    # ==========================================================
    # FORGOT PASSWORD UI
    # ==========================================================
    def build_forgot(self):
        self.create_logo(self.forgot_frame)
        Label(self.forgot_frame, text="Khôi Phục Mật Khẩu", font=("Segoe UI", 18, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(pady=(0, 20))

        f_form = Frame(self.forgot_frame, bg=self.bg_card)
        f_form.pack(fill=X, padx=40)

        Label(f_form, text="Email hoặc SĐT đã đăng ký", font=("Segoe UI", 9, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(anchor=W, pady=(0, 5))
        f_user, self.forgot_info = self.create_input_field(f_form, "✉️", "Nhập email/sđt...")
        f_user.pack(fill=X, pady=(0, 15))

        Label(f_form, text="Mật khẩu mới", font=("Segoe UI", 9, "bold"), bg=self.bg_card, fg=self.text_main).pack(
            anchor=W, pady=(0, 5))
        f_pass, self.forgot_new_pass = self.create_input_field(f_form, "🔒", "Mật khẩu mới...", is_password=True)
        f_pass.pack(fill=X, pady=(0, 25))

        Button(f_form, text="Đặt Lại Mật Khẩu", command=self.dat_lai_mat_khau, font=("Segoe UI", 12, "bold"),
               bg=self.color_primary, fg="white", bd=0, pady=10, cursor="hand2").pack(fill=X)
        Button(f_form, text="← Quay lại đăng nhập", command=self.show_login, bg=self.bg_card, fg=self.text_sub,
               font=("Segoe UI", 9, "underline"), bd=0, cursor="hand2").pack(pady=15)

    # ==========================================================
    # LOGIC XỬ LÝ CHUNG
    # ==========================================================
    def login(self):
        user = self.login_user.get().strip()
        password = self.login_pass.get().strip()

        if user == "Nhập mã người dùng, SĐT, hoặc Email...": user = ""
        if password == "Nhập mật khẩu...": password = ""

        if not user or not password: return messagebox.showerror("Lỗi", "Vui lòng nhập tài khoản và mật khẩu!")

        conn = self.db_connect()
        if not conn: return
        hashed = self.hash_password(password)

        try:
            cur = conn.cursor()
            # 1. ADMIN
            cur.execute("SELECT * FROM QUAN_LY WHERE (MaQuanLy=%s OR Email=%s) AND MatKhau=%s", (user, user, hashed))
            admin = cur.fetchone()
            if admin:
                self.root.destroy()
                os.system(f'python quanly.py "{admin[0]}"')
                return

            # 2. THỦ THƯ
            cur.execute(
                "SELECT TrangThai, MaThuThu FROM THU_THU WHERE (MaThuThu=%s OR Email=%s OR SDT=%s) AND MatKhau=%s",
                (user, user, user, hashed))
            tt = cur.fetchone()
            if tt:
                if tt[0] == "Khóa": return messagebox.showerror("Khóa", "Tài khoản thủ thư đã bị khóa!")
                self.root.destroy()
                os.system(f'python thuthu.py "{tt[1]}"')
                return

            # 3. ĐỘC GIẢ
            cur.execute(
                "SELECT TrangThai, MaDinhDanh FROM DOC_GIA WHERE (MaDinhDanh=%s OR Email=%s OR SDT=%s) AND MatKhau=%s",
                (user, user, user, hashed))
            dg = cur.fetchone()
            if dg:
                if dg[0] == "Khóa": return messagebox.showerror("Khóa", "Tài khoản độc giả đã bị khóa!")
                self.root.destroy()
                os.system(f'python docgia.py "{dg[1]}"')
                return

            messagebox.showerror("Lỗi", "Sai tài khoản hoặc mật khẩu!")
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", str(e))
        finally:
            conn.close()

    def dat_lai_mat_khau(self):
        info = self.forgot_info.get().strip()
        new_pass = self.forgot_new_pass.get().strip()

        if info == "Nhập email/sđt...": info = ""
        if new_pass == "Mật khẩu mới...": new_pass = ""

        if not info or not new_pass: return messagebox.showerror("Lỗi", "Vui lòng nhập đủ thông tin!")

        conn = self.db_connect()
        if not conn: return
        hashed = self.hash_password(new_pass)

        try:
            cur = conn.cursor()
            cur.execute("SELECT MaDinhDanh FROM DOC_GIA WHERE Email=%s OR SDT=%s", (info, info))
            dg = cur.fetchone()
            if dg:
                cur.execute("UPDATE DOC_GIA SET MatKhau=%s WHERE MaDinhDanh=%s", (hashed, dg[0]))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã đổi mật khẩu Độc giả!")
                self.show_login()
                return

            cur.execute("SELECT MaThuThu FROM THU_THU WHERE Email=%s OR SDT=%s", (info, info))
            tt = cur.fetchone()
            if tt:
                cur.execute("UPDATE THU_THU SET MatKhau=%s WHERE MaThuThu=%s", (hashed, tt[0]))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã đổi mật khẩu Thủ thư!")
                self.show_login()
                return

            cur.execute("SELECT MaQuanLy FROM QUAN_LY WHERE Email=%s", (info,))
            ql = cur.fetchone()
            if ql:
                cur.execute("UPDATE QUAN_LY SET MatKhau=%s WHERE MaQuanLy=%s", (hashed, ql[0]))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã đổi mật khẩu Admin!")
                self.show_login()
                return

            messagebox.showerror("Lỗi", "Email/SĐT không tồn tại!")
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", str(e))
        finally:
            conn.close()


if __name__ == "__main__":
    root = Tk()
    app = MainLogin(root)
    root.mainloop()