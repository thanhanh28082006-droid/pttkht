import sys
import os
import time
import mysql.connector
from datetime import datetime, timedelta
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog


class AppQuanLy:
    def __init__(self, root, ma_nv):
        self.root = root
        self.ma_nv = ma_nv
        self.root.title(f"UTH LIBRARY - QUẢN LÝ HỆ THỐNG [{ma_nv}]")
        self.root.state("zoomed")

        # =====================================================
        # BẢNG MÀU CHUẨN THIẾT KẾ ADMIN
        # =====================================================
        self.bg_sidebar = "#2C3E50"
        self.bg_main = "#E8EDF2"
        self.bg_card = "#FFFFFF"
        self.text_main = "#2C3E50"
        self.text_sub = "#7F8C8D"
        self.color_primary = "#3498DB"
        self.color_success = "#27AE60"
        self.color_danger = "#E74C3C"
        self.color_warning = "#F39C12"
        self.sidebar_hover = "#34495E"

        self.root.config(bg=self.bg_main)
        self.setup_style()
        self.get_admin_info()
        self.build_ui()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=self.bg_card, foreground=self.text_main, rowheight=35,
                        font=("Segoe UI", 10), borderwidth=0)
        style.configure("Treeview.Heading", background="#ECF0F1", foreground=self.text_main,
                        font=("Segoe UI", 10, "bold"), borderwidth=0)
        style.map("Treeview", background=[('selected', '#D6EAF8')], foreground=[('selected', self.color_primary)])
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[10, 5])

    def db_connect(self):
        try:
            return mysql.connector.connect(host="localhost", user="root", passwd="", database="ltud")
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", str(e)); return None

    def get_admin_info(self):
        self.admin_name = "Quản lý"
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT HoTen FROM QUAN_LY WHERE MaQuanLy=%s", (self.ma_nv,))
            row = cur.fetchone()
            if row: self.admin_name = row[0]
            conn.close()

    def clear_main(self):
        for widget in self.main_content.winfo_children(): widget.destroy()

    def dang_xuat(self):
        self.root.destroy()
        os.system("python dangnhapp.py")

    # =====================================================
    # LAYOUT CHÍNH (SIDEBAR MỞ RỘNG)
    # =====================================================
    def build_ui(self):
        self.sidebar = Frame(self.root, bg=self.bg_sidebar, width=290)  # Sửa rộng ra 290
        self.sidebar.pack(side=LEFT, fill=Y)
        self.sidebar.pack_propagate(False)

        f_logo = Frame(self.sidebar, bg=self.bg_sidebar)
        f_logo.pack(fill=X, pady=20)
        Label(f_logo, text="📖 UTH", font=("Segoe UI", 24, "bold"), fg="#FFFFFF", bg=self.bg_sidebar).pack()
        Label(f_logo, text="L I B R A R Y", font=("Segoe UI", 9, "bold"), fg="#BDC3C7", bg=self.bg_sidebar).pack()

        self.build_sidebar_menu()

        self.right_container = Frame(self.root, bg=self.bg_main)
        self.right_container.pack(side=RIGHT, fill=BOTH, expand=True)

        self.topbar = Frame(self.right_container, bg=self.bg_card, height=60)
        self.topbar.pack(fill=X)
        self.topbar.pack_propagate(False)

        f_search = Frame(self.topbar, bg=self.bg_card)
        f_search.pack(side=LEFT, padx=20, pady=15)
        Label(f_search, text="🔍", bg=self.bg_card, fg=self.text_sub).pack(side=LEFT)
        Entry(f_search, width=30, font=("Segoe UI", 11), bg=self.bg_card, bd=0, fg=self.text_main).pack(side=LEFT,
                                                                                                        padx=10)

        f_user = Frame(self.topbar, bg=self.bg_card)
        f_user.pack(side=RIGHT, padx=20, pady=10)
        Label(f_user, text="🔔", font=("Segoe UI", 14), bg=self.bg_card, fg=self.text_sub).pack(side=LEFT, padx=15)
        Label(f_user, text="👤", font=("Segoe UI", 18), bg=self.bg_card, fg=self.color_primary).pack(side=LEFT)
        f_name = Frame(f_user, bg=self.bg_card);
        f_name.pack(side=LEFT, padx=5)
        Label(f_name, text=self.admin_name, font=("Segoe UI", 10, "bold"), bg=self.bg_card, fg=self.text_main).pack(
            anchor=W)
        Label(f_name, text="Quản trị viên (Admin)", font=("Segoe UI", 8), bg=self.bg_card, fg=self.text_sub).pack(
            anchor=W)

        self.main_content = Frame(self.right_container, bg=self.bg_main)
        self.main_content.pack(fill=BOTH, expand=True, padx=20, pady=20)

        self.tab_tongquan()

    def build_sidebar_menu(self):
        def create_category(title):
            Label(self.sidebar, text=title, font=("Segoe UI", 8, "bold"), fg="#95A5A6", bg=self.bg_sidebar).pack(
                anchor=W, padx=20, pady=(15, 5))

        def create_btn(icon, text, cmd):
            btn = Button(self.sidebar, text=f"  {icon}   {text}", command=cmd, font=("Segoe UI", 10),
                         bg=self.bg_sidebar, fg="#FFFFFF", activebackground=self.color_primary,
                         activeforeground="#FFFFFF", relief=FLAT, bd=0, anchor="w", padx=20, pady=6, cursor="hand2")
            btn.pack(fill=X, padx=5, pady=1)

        create_category("HỆ THỐNG QUẢN TRỊ")
        create_btn("🏠", "Bảng điều khiển & Cấu hình", self.tab_tongquan)
        create_btn("🧑‍💼", "Quản lý Nhân sự Thủ thư", self.tab_thuthu)
        create_btn("👥", "Quản lý Tài khoản Độc giả", self.tab_docgia)

        create_category("QUẢN LÝ KHO & DANH MỤC")
        create_btn("📖", "Danh mục Sách", self.tab_sach)
        create_btn("📦", "Hóa đơn Nhập sách", self.tab_hoadon)

        create_category("NGHIỆP VỤ MƯỢN TRẢ")
        create_btn("📚", "Duyệt & Giao Sách", self.tab_muonsach)
        create_btn("🔄", "Xử Lý Trả Sách", self.tab_trasach)
        create_btn("⏳", "Gia hạn & Đặt trước", self.tab_yeucau)

        create_category("BÁO CÁO & VI PHẠM")
        create_btn("⚠️", "Quản lý Vi phạm & Phí phạt", self.tab_phiphat)
        create_btn("📊", "Báo cáo Thống kê", self.tab_baocao)

        create_category("CÁ NHÂN")
        create_btn("👤", "Tài Khoản Cá Nhân", self.tab_canhan)
        create_btn("🚪", "Đăng xuất", self.dang_xuat)

    # =====================================================
    # BẢNG ĐIỀU KHIỂN CẬP NHẬT TỔNG QUAN MƯỢN/TRẢ
    # =====================================================
    def tab_tongquan(self):
        self.clear_main()
        Label(self.main_content, text=f"Chào mừng, {self.admin_name} | Bảng Điều Khiển Quản Lý",
              font=("Segoe UI", 18, "bold"), bg=self.bg_main, fg=self.color_primary).pack(anchor=W, pady=(0, 15))

        stats = {"docgia": 0, "sach": 0, "phiphat": 0, "thuthu": 0, "choxuly": 0}
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            try:
                cur.execute("SELECT COUNT(*) FROM DOC_GIA")
                stats["docgia"] = cur.fetchone()[0]
                cur.execute("SELECT IFNULL(SUM(SoLuongTong),0) FROM SACH")
                stats["sach"] = cur.fetchone()[0]
                cur.execute("SELECT IFNULL(SUM(SoTien),0) FROM PHIEU_PHAT WHERE TrangThai='Chưa thanh toán'")
                stats["phiphat"] = cur.fetchone()[0]
                cur.execute("SELECT COUNT(*) FROM THU_THU WHERE TrangThai='Hoạt động'")
                stats["thuthu"] = cur.fetchone()[0]
                cur.execute("SELECT COUNT(*) FROM PHIEU_MUON WHERE TrangThai='Chờ duyệt'")
                stats["choxuly"] = cur.fetchone()[0]
            except:
                pass
            finally:
                conn.close()

        f_stats = Frame(self.main_content, bg=self.bg_main)
        f_stats.pack(fill=X, pady=(0, 15))

        def draw_card(parent, title, val, is_warning=False):
            c = Frame(parent, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
            c.pack(side=LEFT, fill=BOTH, expand=True, padx=5)
            Label(c, text=title, font=("Segoe UI", 10, "bold"), bg=self.bg_card, fg=self.text_main).pack(anchor=W,
                                                                                                         padx=15,
                                                                                                         pady=(15, 5))
            Label(c, text=val, font=("Segoe UI", 20, "bold"), bg=self.bg_card,
                  fg=self.color_danger if is_warning else self.text_main).pack(anchor=W, padx=15, pady=(0, 15))

        draw_card(f_stats, "Tổng Số Độc giả", f"{stats['docgia']:,}")
        draw_card(f_stats, "Tổng số Sách", f"{stats['sach']:,}")
        draw_card(f_stats, "Phí phạt nợ", f"{stats['phiphat']:,} VNĐ")
        draw_card(f_stats, "Số Thủ Thư Hoạt Động", f"{stats['thuthu']}")
        draw_card(f_stats, "Yêu cầu chờ xử lý", f"{stats['choxuly']}", is_warning=True)

        f_grid = Frame(self.main_content, bg=self.bg_main)
        f_grid.pack(fill=BOTH, expand=True)

        col_left = Frame(f_grid, bg=self.bg_main);
        col_left.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
        col_right = Frame(f_grid, bg=self.bg_main);
        col_right.pack(side=LEFT, fill=BOTH, expand=True)

        # MỚI: DANH SÁCH ĐANG MƯỢN / TRỄ HẠN (Thay cho list thủ thư cũ)
        f_tt = Frame(col_left, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_tt.pack(fill=BOTH, expand=True, pady=(0, 10))
        f_tt_head = Frame(f_tt, bg=self.bg_card);
        f_tt_head.pack(fill=X, padx=15, pady=10)
        Label(f_tt_head, text="TỔNG QUAN SÁCH ĐANG MƯỢN / TRỄ HẠN", font=("Segoe UI", 11, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(side=LEFT)

        self.tv_dash_muon = ttk.Treeview(f_tt, columns=("mssv", "ten_dg", "sach", "tt"), show="headings", height=8)
        self.tv_dash_muon.heading("mssv", text="MSSV");
        self.tv_dash_muon.heading("ten_dg", text="Độc giả")
        self.tv_dash_muon.heading("sach", text="Tên Sách");
        self.tv_dash_muon.heading("tt", text="Trạng thái")
        self.tv_dash_muon.column("mssv", width=70);
        self.tv_dash_muon.column("ten_dg", width=120)
        self.tv_dash_muon.pack(fill=BOTH, expand=True, padx=15, pady=(0, 15))

        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT pm.MaDinhDanh, CONCAT(dg.Ho, ' ', dg.Ten), s.TenSach, 
                       IF(pm.HanTra < NOW(), '⚠️ Trễ hạn', 'Đang mượn') 
                FROM PHIEU_MUON pm 
                JOIN DOC_GIA dg ON pm.MaDinhDanh = dg.MaDinhDanh 
                JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon 
                JOIN SACH s ON ct.MaSoSach = s.MaSoSach 
                WHERE pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL 
                ORDER BY pm.HanTra ASC LIMIT 10
            """)
            for r in cur.fetchall(): self.tv_dash_muon.insert("", END, values=r)
            conn.close()

        # CẤU HÌNH THAM SỐ VẬN HÀNH
        f_conf = Frame(col_right, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_conf.pack(fill=BOTH, expand=True)
        Label(f_conf, text="CẤU HÌNH THAM SỐ HỆ THỐNG", font=("Segoe UI", 11, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(anchor=W, padx=15, pady=10)

        f_c_grid = Frame(f_conf, bg=self.bg_card);
        f_c_grid.pack(fill=X, padx=15)
        Label(f_c_grid, text="Phí trả muộn (VNĐ/ngày):", bg=self.bg_card, font=("Segoe UI", 10)).grid(row=0, column=0,
                                                                                                      pady=10, sticky=W)
        self.dash_txt_phat = Entry(f_c_grid, width=20, bg="#F8F9FA", font=("Segoe UI", 11), bd=1);
        self.dash_txt_phat.grid(row=0, column=1, padx=20, ipady=4)

        Label(f_c_grid, text="Số sách tối đa (cuốn):", bg=self.bg_card, font=("Segoe UI", 10)).grid(row=1, column=0,
                                                                                                    pady=10, sticky=W)
        self.dash_txt_sl = Entry(f_c_grid, width=20, bg="#F8F9FA", font=("Segoe UI", 11), bd=1);
        self.dash_txt_sl.grid(row=1, column=1, padx=20, ipady=4)

        Label(f_c_grid, text="Thời gian mượn (ngày):", bg=self.bg_card, font=("Segoe UI", 10)).grid(row=2, column=0,
                                                                                                    pady=10, sticky=W)
        self.dash_txt_ngay = Entry(f_c_grid, width=20, bg="#F8F9FA", font=("Segoe UI", 11), bd=1);
        self.dash_txt_ngay.grid(row=2, column=1, padx=20, ipady=4)

        Button(f_conf, text="LƯU CẤU HÌNH", command=self.dash_luu_cauhinh, bg=self.color_success, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, pady=10).pack(fill=X, padx=15, pady=(20, 15))
        self.dash_load_cauhinh()

    def dash_load_cauhinh(self):
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT MaxNgayMuon, MaxSachMuon, PhiPhatNgay FROM CAU_HINH WHERE Id=1")
            r = cur.fetchone()
            if r:
                self.dash_txt_ngay.insert(0, str(r[0]));
                self.dash_txt_sl.insert(0, str(r[1]));
                self.dash_txt_phat.insert(0, str(r[2]))
            conn.close()

    def dash_luu_cauhinh(self):
        try:
            ngay, sl, phat = int(self.dash_txt_ngay.get()), int(self.dash_txt_sl.get()), int(self.dash_txt_phat.get())
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE CAU_HINH SET MaxNgayMuon=%s, MaxSachMuon=%s, PhiPhatNgay=%s WHERE Id=1",
                            (ngay, sl, phat))
                conn.commit();
                conn.close()
                messagebox.showinfo("Thành công", "Đã lưu tham số cấu hình thành công!")
                self.tab_tongquan()
        except:
            messagebox.showerror("Lỗi", "Vui lòng nhập đúng định dạng số nguyên!")

    # =====================================================
    # UC-20: QUẢN LÝ NHÂN SỰ THỦ THƯ (CÓ THANH TÌM KIẾM)
    # =====================================================
    def tab_thuthu(self):
        self.clear_main()
        Label(self.main_content, text="🧑‍💼 QUẢN LÝ NHÂN SỰ THỦ THƯ", font=("Segoe UI", 22, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(pady=10)

        # MỚI: THANH TÌM KIẾM
        f_search_tk = Frame(self.main_content, bg=self.bg_main)
        f_search_tk.pack(fill=X, padx=20, pady=(0, 10))
        Label(f_search_tk, text="Tìm kiếm (Mã/Tên):", bg=self.bg_main, font=("Segoe UI", 10, "bold")).pack(side=LEFT)
        self.e_tk_tt = Entry(f_search_tk, width=30, font=("Segoe UI", 11));
        self.e_tk_tt.pack(side=LEFT, padx=10, ipady=3)
        Button(f_search_tk, text="Tìm Kiếm", command=self.load_thuthu, bg=self.color_primary, fg="white",
               font=("Segoe UI", 9, "bold"), bd=0, padx=15).pack(side=LEFT)

        f_in = LabelFrame(self.main_content, text="Hồ sơ nhân sự", bg=self.bg_card, font=("Segoe UI", 11, "bold"),
                          fg=self.color_primary)
        f_in.pack(fill=X, padx=20, pady=5, ipadx=10, ipady=5)
        Label(f_in, text="Mã NV:", bg=self.bg_card).grid(row=0, column=0, padx=5, pady=5)
        self.e_ma_tt = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_ma_tt.grid(row=0, column=1, ipady=4)
        Label(f_in, text="Họ Tên:", bg=self.bg_card).grid(row=0, column=2, padx=5, pady=5)
        self.e_hoten_tt = Entry(f_in, width=25, bg=self.bg_main, bd=0);
        self.e_hoten_tt.grid(row=0, column=3, ipady=4)
        Label(f_in, text="Email:", bg=self.bg_card).grid(row=1, column=0, padx=5, pady=5)
        self.e_email_tt = Entry(f_in, width=25, bg=self.bg_main, bd=0);
        self.e_email_tt.grid(row=1, column=1, columnspan=2, sticky="w", ipady=4)
        Label(f_in, text="SĐT:", bg=self.bg_card).grid(row=1, column=3, padx=5, pady=5)
        self.e_sdt_tt = Entry(f_in, width=20, bg=self.bg_main, bd=0);
        self.e_sdt_tt.grid(row=1, column=4, sticky="w", ipady=4)

        Button(f_in, text="Tạo Tài Khoản Mới", command=self.them_thuthu, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=10, pady=5).grid(row=0, column=5, padx=10)
        Button(f_in, text="Cập Nhật", command=self.sua_thuthu, bg=self.color_primary, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=10, pady=5).grid(row=1, column=5, padx=10)

        self.tv_tt = ttk.Treeview(self.main_content, columns=("ma", "hoten", "email", "sdt", "tt"), show="headings",
                                  height=8)
        for c, h in [("ma", "Mã NV"), ("hoten", "Họ Tên"), ("email", "Email"), ("sdt", "SĐT"),
                     ("tt", "Trạng Thái")]: self.tv_tt.heading(c, text=h)
        self.tv_tt.pack(fill=BOTH, expand=True, padx=20, pady=10)
        self.tv_tt.bind("<ButtonRelease-1>", self.click_thuthu)
        self.load_thuthu()

        f_btn = Frame(self.main_content, bg=self.bg_main);
        f_btn.pack(pady=10)
        Button(f_btn, text="Khóa / Mở Khóa Tài Khoản", command=self.khoa_thuthu, bg=self.color_danger, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=8).pack(side=LEFT, padx=10)
        Button(f_btn, text="Cấp lại Mật khẩu mặc định ('123')", command=self.reset_pass, bg="#8E44AD", fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=8).pack(side=LEFT, padx=10)

    def load_thuthu(self):
        self.tv_tt.delete(*self.tv_tt.get_children())
        tk = self.e_tk_tt.get() if hasattr(self, 'e_tk_tt') else ""
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT MaThuThu, CONCAT(Ho, ' ', Ten), Email, SDT, TrangThai FROM THU_THU WHERE MaThuThu LIKE %s OR Ho LIKE %s OR Ten LIKE %s",
                (f"%{tk}%", f"%{tk}%", f"%{tk}%"))
            for r in cur.fetchall(): self.tv_tt.insert("", END, values=r)
            conn.close()

    def click_thuthu(self, event):
        sel = self.tv_tt.focus()
        if not sel: return
        item = self.tv_tt.item(sel)['values']
        self.e_ma_tt.delete(0, END);
        self.e_ma_tt.insert(0, item[0])
        self.e_hoten_tt.delete(0, END);
        self.e_hoten_tt.insert(0, item[1])
        self.e_email_tt.delete(0, END);
        self.e_email_tt.insert(0, item[2])
        self.e_sdt_tt.delete(0, END);
        self.e_sdt_tt.insert(0, '0' + str(item[3]) if str(item[3]).isdigit() else item[3])

    def them_thuthu(self):
        ma, hoten = self.e_ma_tt.get().strip(), self.e_hoten_tt.get().strip()
        if not ma: ma = f"TT{int(time.time())}"
        if not hoten: return messagebox.showerror("Lỗi", "Nhập Họ Tên!")
        tach = hoten.split();
        ho = tach[0];
        ten = " ".join(tach[1:]) if len(tach) > 1 else ""
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO THU_THU (MaThuThu, MatKhau, Ho, Ten, Email, SDT, TrangThai) VALUES (%s, '123', %s, %s, %s, %s, 'Hoạt động')",
                    (ma, ho, ten, self.e_email_tt.get(), self.e_sdt_tt.get()))
                conn.commit();
                self.load_thuthu()
                messagebox.showinfo("Thành công", f"Đã tạo tài khoản nhân viên!\nMã NV: {ma}\nPass mặc định: 123")
            except:
                messagebox.showerror("Lỗi", "Mã NV đã tồn tại!")
            finally:
                conn.close()

    def sua_thuthu(self):
        ma, hoten = self.e_ma_tt.get().strip(), self.e_hoten_tt.get().strip()
        if not ma or not hoten: return
        tach = hoten.split();
        ho = tach[0];
        ten = " ".join(tach[1:]) if len(tach) > 1 else ""
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE THU_THU SET Ho=%s, Ten=%s, Email=%s, SDT=%s WHERE MaThuThu=%s",
                        (ho, ten, self.e_email_tt.get(), self.e_sdt_tt.get(), ma))
            conn.commit();
            conn.close();
            self.load_thuthu();
            messagebox.showinfo("Thành công", "Đã cập nhật hồ sơ nhân sự!")

    def khoa_thuthu(self):
        sel = self.tv_tt.focus()
        if not sel: return
        ma, tt = self.tv_tt.item(sel)['values'][0], self.tv_tt.item(sel)['values'][4]
        new_tt = "Khóa" if tt == "Hoạt động" else "Hoạt động"
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE THU_THU SET TrangThai=%s WHERE MaThuThu=%s", (new_tt, ma))
            conn.commit();
            conn.close();
            self.load_thuthu()

    def reset_pass(self):
        sel = self.tv_tt.focus()
        if not sel: return
        ma = self.tv_tt.item(sel)['values'][0]
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE THU_THU SET MatKhau='123' WHERE MaThuThu=%s", (ma,))
            conn.commit();
            conn.close();
            messagebox.showinfo("Thành công", "Đã reset mật khẩu của nhân viên này về '123'")

    # =====================================================
    # UC-13: QUẢN LÝ ĐỘC GIẢ (CÓ THANH TÌM KIẾM)
    # =====================================================
    def tab_docgia(self):
        self.clear_main()
        Label(self.main_content, text="👥 QUẢN LÝ TÀI KHOẢN ĐỘC GIẢ", font=("Segoe UI", 22, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(pady=15)

        # MỚI: THANH TÌM KIẾM
        f_search_dg = Frame(self.main_content, bg=self.bg_main)
        f_search_dg.pack(fill=X, padx=20, pady=(0, 10))
        Label(f_search_dg, text="Tìm kiếm (MSSV/Tên):", bg=self.bg_main, font=("Segoe UI", 10, "bold")).pack(side=LEFT)
        self.e_tk_dg = Entry(f_search_dg, width=30, font=("Segoe UI", 11));
        self.e_tk_dg.pack(side=LEFT, padx=10, ipady=3)
        Button(f_search_dg, text="Tìm Kiếm", command=self.load_docgia, bg=self.color_primary, fg="white",
               font=("Segoe UI", 9, "bold"), bd=0, padx=15).pack(side=LEFT)

        f_in = LabelFrame(self.main_content, text="Tạo tài khoản mới / Cập nhật", bg=self.bg_card,
                          font=("Segoe UI", 10, "bold"), fg=self.color_primary)
        f_in.pack(fill=X, padx=20, pady=5, ipadx=10, ipady=5)
        Label(f_in, text="MSSV:", bg=self.bg_card).grid(row=0, column=0, padx=5, pady=5, sticky=W)
        self.e_dg_ma = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_dg_ma.grid(row=0, column=1, padx=5, pady=5, ipady=4)
        Label(f_in, text="Họ Tên:", bg=self.bg_card).grid(row=0, column=2, padx=5, pady=5, sticky=W)
        self.e_dg_ten = Entry(f_in, width=30, bg=self.bg_main, bd=0);
        self.e_dg_ten.grid(row=0, column=3, padx=5, pady=5, ipady=4)
        Label(f_in, text="Email:", bg=self.bg_card).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.e_dg_email = Entry(f_in, width=25, bg=self.bg_main, bd=0);
        self.e_dg_email.grid(row=1, column=1, columnspan=2, padx=5, pady=5, ipady=4, sticky=W)
        Label(f_in, text="SĐT:", bg=self.bg_card).grid(row=1, column=3, padx=5, pady=5, sticky=W)
        self.e_dg_sdt = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_dg_sdt.grid(row=1, column=4, padx=5, pady=5, ipady=4, sticky=W)

        f_btn_dg = Frame(f_in, bg=self.bg_card)
        f_btn_dg.grid(row=2, column=0, columnspan=5, pady=10)
        Button(f_btn_dg, text="Tạo Tài Khoản", command=self.them_docgia, bg=self.color_success, fg="white",
               font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)
        Button(f_btn_dg, text="Cập Nhật", command=self.sua_docgia, bg=self.color_primary, fg="white",
               font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)
        Button(f_btn_dg, text="Khóa TK (Vi phạm)", command=lambda: self.khoa_dg("Khóa"), bg=self.color_danger,
               fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)
        Button(f_btn_dg, text="Mở Khóa TK", command=lambda: self.khoa_dg("Hoạt động"), bg=self.color_warning,
               fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)

        self.tv_dg = ttk.Treeview(self.main_content, columns=("ma", "hoten", "email", "sdt", "tt"), show="headings",
                                  height=8)
        for c, h in [("ma", "MSSV"), ("hoten", "Họ Tên"), ("email", "Email"), ("sdt", "SĐT"),
                     ("tt", "Trạng thái")]: self.tv_dg.heading(c, text=h)
        self.tv_dg.pack(fill=BOTH, expand=True, padx=20, pady=10)
        self.tv_dg.bind("<ButtonRelease-1>", self.click_docgia)
        self.load_docgia()

    def load_docgia(self):
        self.tv_dg.delete(*self.tv_dg.get_children())
        tk = self.e_tk_dg.get() if hasattr(self, 'e_tk_dg') else ""
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT MaDinhDanh, CONCAT(Ho, ' ', Ten), Email, SDT, TrangThai FROM DOC_GIA WHERE MaDinhDanh LIKE %s OR Ho LIKE %s OR Ten LIKE %s",
                (f"%{tk}%", f"%{tk}%", f"%{tk}%"))
            for r in cur.fetchall(): self.tv_dg.insert("", END, values=r)
            conn.close()

    def click_docgia(self, event):
        sel = self.tv_dg.focus()
        if not sel: return
        item = self.tv_dg.item(sel)['values']
        self.e_dg_ma.delete(0, END);
        self.e_dg_ma.insert(0, item[0])
        self.e_dg_ten.delete(0, END);
        self.e_dg_ten.insert(0, item[1])
        self.e_dg_email.delete(0, END);
        self.e_dg_email.insert(0, item[2])
        self.e_dg_sdt.delete(0, END);
        self.e_dg_sdt.insert(0, '0' + str(item[3]) if str(item[3]).isdigit() else item[3])

    def them_docgia(self):
        ma, hoten, email, sdt = self.e_dg_ma.get(), self.e_dg_ten.get(), self.e_dg_email.get(), self.e_dg_sdt.get()
        if not ma or not hoten: return messagebox.showerror("Lỗi", "Nhập MSSV và Họ Tên!")
        tach = hoten.split();
        ho = tach[0];
        ten = " ".join(tach[1:]) if len(tach) > 1 else ""
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO DOC_GIA (MaDinhDanh, Ho, Ten, Email, SDT, MatKhau, TrangThai) VALUES (%s,%s,%s,%s,%s,'123','Hoạt động')",
                    (ma, ho, ten, email, sdt))
                conn.commit();
                self.load_docgia();
                messagebox.showinfo("Thành công", f"Đã tạo tài khoản Độc giả!\nMSSV: {ma}\nPass mặc định: 123")
            except:
                messagebox.showerror("Lỗi", "MSSV đã tồn tại!")
            finally:
                conn.close()

    def sua_docgia(self):
        ma, hoten, email, sdt = self.e_dg_ma.get(), self.e_dg_ten.get(), self.e_dg_email.get(), self.e_dg_sdt.get()
        tach = hoten.split();
        ho = tach[0];
        ten = " ".join(tach[1:]) if len(tach) > 1 else ""
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("UPDATE DOC_GIA SET Ho=%s, Ten=%s, Email=%s, SDT=%s WHERE MaDinhDanh=%s",
                            (ho, ten, email, sdt, ma))
                conn.commit();
                self.load_docgia();
                messagebox.showinfo("Thành công", "Đã cập nhật!")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def khoa_dg(self, tt):
        sel = self.tv_dg.focus()
        if not sel: return messagebox.showwarning("Cảnh báo", "Chọn độc giả cần xử lý!")
        ma = self.tv_dg.item(sel)['values'][0]
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE DOC_GIA SET TrangThai=%s WHERE MaDinhDanh=%s", (tt, ma))
            conn.commit();
            conn.close();
            self.load_docgia()
            messagebox.showinfo("Thành công", f"Đã chuyển trạng thái tài khoản thành: {tt}")

    # =====================================================
    # UC-12: QUẢN LÝ SÁCH (CÓ THANH TÌM KIẾM)
    # =====================================================
    def tab_sach(self):
        self.clear_main()
        Label(self.main_content, text="📚 QUẢN LÝ DANH MỤC SÁCH", font=("Segoe UI", 22, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(pady=10)

        # MỚI: THANH TÌM KIẾM
        f_search_sach = Frame(self.main_content, bg=self.bg_main)
        f_search_sach.pack(fill=X, padx=20, pady=(0, 10))
        Label(f_search_sach, text="Tìm kiếm (Mã/Tên Sách):", bg=self.bg_main, font=("Segoe UI", 10, "bold")).pack(
            side=LEFT)
        self.e_tk_sach = Entry(f_search_sach, width=30, font=("Segoe UI", 11));
        self.e_tk_sach.pack(side=LEFT, padx=10, ipady=3)
        Button(f_search_sach, text="Tìm Kiếm", command=self.load_sach, bg=self.color_primary, fg="white",
               font=("Segoe UI", 9, "bold"), bd=0, padx=15).pack(side=LEFT)

        f_in = LabelFrame(self.main_content, text="Thông tin sách", bg=self.bg_card, font=("Segoe UI", 11, "bold"),
                          fg=self.color_primary)
        f_in.pack(fill=X, padx=20, pady=5, ipadx=10, ipady=5)
        self.e_masach = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_masach.grid(row=0, column=1, padx=5, pady=5, ipady=4)
        self.e_tensach = Entry(f_in, width=30, bg=self.bg_main, bd=0);
        self.e_tensach.grid(row=0, column=3, padx=5, pady=5, ipady=4)
        self.e_nxb = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_nxb.grid(row=0, column=5, padx=5, pady=5, ipady=4)
        self.e_vitri = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_vitri.grid(row=1, column=1, padx=5, pady=5, ipady=4)
        self.e_soluong = Entry(f_in, width=15, bg=self.bg_main, bd=0);
        self.e_soluong.grid(row=1, column=3, padx=5, pady=5, ipady=4)

        Label(f_in, text="Mã Sách:", bg=self.bg_card).grid(row=0, column=0);
        Label(f_in, text="Tên Sách:", bg=self.bg_card).grid(row=0, column=2);
        Label(f_in, text="Mã NXB:", bg=self.bg_card).grid(row=0, column=4)
        Label(f_in, text="Vị trí kệ:", bg=self.bg_card).grid(row=1, column=0);
        Label(f_in, text="Tổng SL:", bg=self.bg_card).grid(row=1, column=2)
        Button(f_in, text="Thêm Mới", command=self.them_sach, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=10, pady=5).grid(row=1, column=4, padx=5)
        Button(f_in, text="Cập Nhật", command=self.sua_sach, bg=self.color_primary, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=10, pady=5).grid(row=1, column=5, padx=5)

        self.tv_sach = ttk.Treeview(self.main_content, columns=("ma", "ten", "nxb", "vitri", "tong", "san"),
                                    show="headings", height=10)
        for c, h in [("ma", "Mã Sách"), ("ten", "Tên Sách"), ("nxb", "Mã NXB"), ("vitri", "Vị Trí Kệ"),
                     ("tong", "Tổng Kho"), ("san", "Sẵn Sàng")]: self.tv_sach.heading(c, text=h)
        self.tv_sach.pack(fill=BOTH, expand=True, padx=20, pady=10)
        self.tv_sach.bind("<ButtonRelease-1>", self.click_sach)
        self.load_sach()

    def load_sach(self):
        self.tv_sach.delete(*self.tv_sach.get_children())
        tk = self.e_tk_sach.get() if hasattr(self, 'e_tk_sach') else ""
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT MaSoSach, TenSach, MaNXB, ViTriKe, SoLuongTong, SoLuongSanSang FROM SACH WHERE MaSoSach LIKE %s OR TenSach LIKE %s",
                (f"%{tk}%", f"%{tk}%"))
            for r in cur.fetchall(): self.tv_sach.insert("", END, values=r)
            conn.close()

    def click_sach(self, event):
        sel = self.tv_sach.focus()
        if not sel: return
        item = self.tv_sach.item(sel)['values']
        self.e_masach.delete(0, END);
        self.e_masach.insert(0, item[0])
        self.e_tensach.delete(0, END);
        self.e_tensach.insert(0, item[1])
        self.e_nxb.delete(0, END);
        self.e_nxb.insert(0, item[2])
        self.e_vitri.delete(0, END);
        self.e_vitri.insert(0, item[3])
        self.e_soluong.delete(0, END);
        self.e_soluong.insert(0, item[4])

    def them_sach(self):
        ma, ten, nxb, vt, sl = self.e_masach.get(), self.e_tensach.get(), self.e_nxb.get(), self.e_vitri.get(), self.e_soluong.get()
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO SACH (MaSoSach, TenSach, MaNXB, ViTriKe, SoLuongTong, SoLuongSanSang) VALUES (%s,%s,%s,%s,%s,%s)",
                    (ma, ten, nxb, vt, sl, sl))
                conn.commit();
                self.load_sach();
                messagebox.showinfo("Thành công", "Đã thêm!")
            except:
                messagebox.showerror("Lỗi", "Mã sách đã tồn tại hoặc NXB sai!")
            finally:
                conn.close()

    def sua_sach(self):
        ma, ten, nxb, vt, sl = self.e_masach.get(), self.e_tensach.get(), self.e_nxb.get(), self.e_vitri.get(), self.e_soluong.get()
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute(
                    "UPDATE SACH SET TenSach=%s, MaNXB=%s, ViTriKe=%s, SoLuongSanSang = SoLuongSanSang + (%s - SoLuongTong), SoLuongTong=%s WHERE MaSoSach=%s",
                    (ten, nxb, vt, sl, sl, ma))
                conn.commit();
                self.load_sach()
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    # =====================================================
    # UC-22: HÓA ĐƠN NHẬP SÁCH
    # =====================================================
    def tab_hoadon(self):
        self.clear_main()
        Label(self.main_content, text="📦 QUẢN LÝ HÓA ĐƠN NHẬP SÁCH", font=("Segoe UI", 18, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(anchor=W, padx=20, pady=(0, 10))

        f_in = LabelFrame(self.main_content, text="Chi tiết hóa đơn", bg=self.bg_card, font=("Segoe UI", 10, "bold"),
                          fg=self.color_primary)
        f_in.pack(fill=X, padx=20, pady=5, ipadx=10, ipady=5)

        Label(f_in, text="Mã Hóa Đơn:", bg=self.bg_card).grid(row=0, column=0, padx=5, pady=5, sticky=W)
        self.e_mahd = Entry(f_in, width=20, bg=self.bg_main, bd=0);
        self.e_mahd.grid(row=0, column=1, padx=5, pady=5, ipady=4)

        Label(f_in, text="Nhà Cung Cấp:", bg=self.bg_card).grid(row=0, column=2, padx=5, pady=5, sticky=W)
        self.e_ncc = Entry(f_in, width=40, bg=self.bg_main, bd=0);
        self.e_ncc.grid(row=0, column=3, padx=5, pady=5, ipady=4)

        Label(f_in, text="Ngày Nhập (YYYY-MM-DD):", bg=self.bg_card).grid(row=1, column=0, padx=5, pady=5, sticky=W)
        self.e_ngayhd = Entry(f_in, width=20, bg=self.bg_main, bd=0);
        self.e_ngayhd.grid(row=1, column=1, padx=5, pady=5, ipady=4)

        Label(f_in, text="Tổng Tiền (VNĐ):", bg=self.bg_card).grid(row=1, column=2, padx=5, pady=5, sticky=W)
        self.e_tienhd = Entry(f_in, width=20, bg=self.bg_main, bd=0);
        self.e_tienhd.grid(row=1, column=3, padx=5, pady=5, ipady=4, sticky=W)

        f_btn = Frame(f_in, bg=self.bg_card)
        f_btn.grid(row=2, column=0, columnspan=4, pady=10)
        Button(f_btn, text="Thêm Mới Hóa Đơn", command=self.them_hoadon, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)
        Button(f_btn, text="Cập Nhật", command=self.sua_hoadon, bg=self.color_primary, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=15, pady=5).pack(side=LEFT, padx=10)

        self.tv_hd = ttk.Treeview(self.main_content, columns=("ma", "ncc", "ngay", "tien"), show="headings", height=8)
        for c, h in [("ma", "Mã HĐ"), ("ncc", "Nhà Cung Cấp"), ("ngay", "Ngày Nhập"),
                     ("tien", "Tổng Tiền (VNĐ)")]: self.tv_hd.heading(c, text=h)
        self.tv_hd.pack(fill=BOTH, expand=True, padx=20, pady=10)
        self.tv_hd.bind("<ButtonRelease-1>", self.click_hoadon)
        self.load_hoadon()

    def load_hoadon(self):
        self.tv_hd.delete(*self.tv_hd.get_children())
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT MaHoaDon, NhaCungCap, NgayNhap, TongTien FROM HOA_DON_NHAP")
                for r in cur.fetchall(): self.tv_hd.insert("", END, values=r)
            except:
                pass
            finally:
                conn.close()

    def click_hoadon(self, event):
        sel = self.tv_hd.focus()
        if not sel: return
        item = self.tv_hd.item(sel)['values']
        self.e_mahd.delete(0, END);
        self.e_mahd.insert(0, item[0])
        self.e_ncc.delete(0, END);
        self.e_ncc.insert(0, item[1])
        self.e_ngayhd.delete(0, END);
        self.e_ngayhd.insert(0, item[2])
        self.e_tienhd.delete(0, END);
        self.e_tienhd.insert(0, item[3])

    def them_hoadon(self):
        ma, ncc, ngay, tien = self.e_mahd.get(), self.e_ncc.get(), self.e_ngayhd.get(), self.e_tienhd.get()
        if not ma or not ncc: return messagebox.showerror("Lỗi", "Nhập Mã Hóa đơn và Nhà cung cấp!")
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO HOA_DON_NHAP (MaHoaDon, NhaCungCap, NgayNhap, TongTien, GhiChu) VALUES (%s,%s,%s,%s,'')",
                    (ma, ncc, ngay, tien))
                conn.commit();
                self.load_hoadon();
                messagebox.showinfo("Thành công", "Đã lưu hóa đơn nhập sách!")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def sua_hoadon(self):
        ma, ncc, ngay, tien = self.e_mahd.get(), self.e_ncc.get(), self.e_ngayhd.get(), self.e_tienhd.get()
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("UPDATE HOA_DON_NHAP SET NhaCungCap=%s, NgayNhap=%s, TongTien=%s WHERE MaHoaDon=%s",
                            (ncc, ngay, tien, ma))
                conn.commit();
                self.load_hoadon();
                messagebox.showinfo("Thành công", "Đã cập nhật hóa đơn!")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    # =====================================================
    # UC-14: DUYỆT YÊU CẦU & TẠO PHIẾU MƯỢN TẠI QUẦY (THÊM TÊN ĐỘC GIẢ)
    # =====================================================
    def tab_muonsach(self):
        self.clear_main()
        Label(self.main_content, text="📚 DUYỆT YÊU CẦU & TẠO PHIẾU MƯỢN TẠI QUẦY", font=("Segoe UI", 18, "bold"),
              bg=self.bg_main, fg=self.text_main).pack(anchor=W, padx=20, pady=(0, 10))

        f_grid = Frame(self.main_content, bg=self.bg_main);
        f_grid.pack(fill=BOTH, expand=True, padx=20)

        f_left = Frame(f_grid, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_left.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
        Label(f_left, text="Danh sách Yêu cầu mượn (Online)", font=("Segoe UI", 11, "bold"), bg=self.bg_card).pack(
            pady=10)

        self.tv_duyet = ttk.Treeview(f_left, columns=("ma", "mssv", "ten_dg", "ngay"), show="headings", height=10)
        for c, h in [("ma", "Mã Phiếu"), ("mssv", "MSSV"), ("ten_dg", "Tên Người Mượn"),
                     ("ngay", "Ngày Gửi")]: self.tv_duyet.heading(c, text=h)
        self.tv_duyet.column("mssv", width=80);
        self.tv_duyet.column("ten_dg", width=150)
        self.tv_duyet.pack(fill=BOTH, expand=True, padx=10, pady=5)

        f_btn_l = Frame(f_left, bg=self.bg_card);
        f_btn_l.pack(pady=10)
        Button(f_btn_l, text="Duyệt Giao Sách", command=self.duyet_giao_sach, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=15, pady=8).pack(side=LEFT, padx=5)
        Button(f_btn_l, text="Hủy (Quá hạn không lấy)", command=self.huy_yeu_cau, bg=self.color_danger, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=15, pady=8).pack(side=LEFT, padx=5)

        f_right = Frame(f_grid, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_right.pack(side=LEFT, fill=BOTH, expand=True)
        Label(f_right, text="Tạo Phiếu Mượn Trực Tiếp", font=("Segoe UI", 11, "bold"), bg=self.bg_card).pack(pady=10)

        Label(f_right, text="MSSV / Mã Độc Giả:", bg=self.bg_card).pack(anchor=W, padx=20, pady=(10, 2))
        self.e_qmssv = Entry(f_right, font=("Segoe UI", 12), bg=self.bg_main, bd=0);
        self.e_qmssv.pack(fill=X, padx=20, ipady=6)

        Label(f_right, text="Quét Barcode / Mã Sách:", bg=self.bg_card).pack(anchor=W, padx=20, pady=(10, 2))
        self.e_qmasach = Entry(f_right, font=("Segoe UI", 12), bg=self.bg_main, bd=0);
        self.e_qmasach.pack(fill=X, padx=20, ipady=6)

        Button(f_right, text="TẠO PHIẾU GIAO SÁCH", command=self.tao_phieu_quay, bg=self.color_primary, fg="white",
               font=("Segoe UI", 12, "bold"), bd=0, pady=10).pack(fill=X, padx=20, pady=30)

        self.load_cho_duyet()

    def load_cho_duyet(self):
        self.tv_duyet.delete(*self.tv_duyet.get_children())
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT pm.MaPhieuMuon, pm.MaDinhDanh, CONCAT(dg.Ho, ' ', dg.Ten), pm.NgayTao 
                FROM PHIEU_MUON pm JOIN DOC_GIA dg ON pm.MaDinhDanh = dg.MaDinhDanh 
                WHERE pm.TrangThai='Chờ duyệt'
            """)
            for r in cur.fetchall(): self.tv_duyet.insert("", END, values=r)
            conn.close()

    def duyet_giao_sach(self):
        sel = self.tv_duyet.focus()
        if not sel: return messagebox.showwarning("Cảnh báo", "Chọn một yêu cầu để duyệt!")
        ma_phieu = self.tv_duyet.item(sel)['values'][0]
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT MaxNgayMuon FROM CAU_HINH WHERE Id=1")
                hantra = datetime.now() + timedelta(days=cur.fetchone()[0])
                cur.execute(
                    "UPDATE PHIEU_MUON SET TrangThai='Đang mượn', NgayMuonThucTe=%s, HanTra=%s, MaThuThu=NULL WHERE MaPhieuMuon=%s",
                    (datetime.now(), hantra, ma_phieu))
                conn.commit();
                self.load_cho_duyet();
                messagebox.showinfo("Thành công", "Đã duyệt và ghi nhận giao sách cho độc giả!")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def huy_yeu_cau(self):
        sel = self.tv_duyet.focus()
        if not sel: return
        ma_phieu = self.tv_duyet.item(sel)['values'][0]
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("UPDATE PHIEU_MUON SET TrangThai='Đã hủy' WHERE MaPhieuMuon=%s", (ma_phieu,))
                cur.execute("SELECT MaSoSach FROM CHI_TIET_MUON WHERE MaPhieuMuon=%s", (ma_phieu,))
                masach = cur.fetchone()[0]
                cur.execute("UPDATE SACH SET SoLuongSanSang = SoLuongSanSang + 1 WHERE MaSoSach=%s", (masach,))
                conn.commit();
                self.load_cho_duyet();
                messagebox.showinfo("Hủy", "Đã hủy yêu cầu do độc giả không đến nhận sách.")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def tao_phieu_quay(self):
        mssv, masach = self.e_qmssv.get().strip(), self.e_qmasach.get().strip()
        if not mssv or not masach: return messagebox.showerror("Lỗi", "Nhập đủ MSSV và Mã sách!")

        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT TrangThai FROM DOC_GIA WHERE MaDinhDanh=%s", (mssv,))
                row_dg = cur.fetchone()
                if not row_dg: return messagebox.showerror("Lỗi", "Độc giả không tồn tại!")
                if row_dg[0] == "Khóa": return messagebox.showerror("Từ chối",
                                                                    "Tài khoản độc giả này đang bị KHÓA do nợ phạt!")

                cur.execute("SELECT MaxSachMuon, MaxNgayMuon FROM CAU_HINH WHERE Id=1")
                ch = cur.fetchone();
                max_sach, max_ngay = ch[0], ch[1]
                cur.execute(
                    "SELECT COUNT(*) FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon WHERE pm.MaDinhDanh=%s AND pm.TrangThai IN ('Chờ duyệt', 'Đang mượn') AND ct.NgayTraThucTe IS NULL",
                    (mssv,))
                if cur.fetchone()[0] >= max_sach: return messagebox.showerror("Từ chối",
                                                                              f"Độc giả này đã mượn tối đa {max_sach} cuốn sách!")

                cur.execute("SELECT SoLuongSanSang FROM SACH WHERE MaSoSach=%s", (masach,))
                row_s = cur.fetchone()
                if not row_s: return messagebox.showerror("Lỗi", "Mã sách không tồn tại!")
                if int(row_s[0]) <= 0: return messagebox.showerror("Lỗi", "Cuốn sách này đã hết trong kho!")

                ma_phieu = "PM" + str(int(time.time()))
                hantra = datetime.now() + timedelta(days=max_ngay)
                cur.execute(
                    "INSERT INTO PHIEU_MUON (MaPhieuMuon, MaDinhDanh, MaThuThu, TrangThai, NgayMuonThucTe, HanTra) VALUES (%s, %s, NULL, 'Đang mượn', %s, %s)",
                    (ma_phieu, mssv, datetime.now(), hantra))
                cur.execute("INSERT INTO CHI_TIET_MUON (MaPhieuMuon, MaSoSach) VALUES (%s, %s)", (ma_phieu, masach))
                cur.execute("UPDATE SACH SET SoLuongSanSang = SoLuongSanSang - 1 WHERE MaSoSach=%s", (masach,))
                conn.commit()
                messagebox.showinfo("Thành công", f"Đã giao sách trực tiếp thành công!\nMã phiếu: {ma_phieu}")
                self.e_qmssv.delete(0, END);
                self.e_qmasach.delete(0, END)
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    # =====================================================
    # UC-15: XỬ LÝ TRẢ SÁCH VÀ TỰ ĐỘNG PHẠT (THÊM TÊN ĐỘC GIẢ)
    # =====================================================
    def tab_trasach(self):
        self.clear_main()
        Label(self.main_content, text="🔄 GHI NHẬN TRẢ SÁCH & XỬ LÝ VI PHẠM", font=("Segoe UI", 18, "bold"),
              bg=self.bg_main, fg=self.text_main).pack(anchor=W, padx=20, pady=(0, 10))

        f_tk = Frame(self.main_content, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_tk.pack(fill=X, padx=20, pady=10, ipadx=10, ipady=10)
        Label(f_tk, text="Mã Phiếu hoặc MSSV:", bg=self.bg_card, font=("Segoe UI", 10, "bold")).pack(side=LEFT,
                                                                                                     padx=(15, 5))
        self.e_tra_tk = Entry(f_tk, width=30, font=("Segoe UI", 12), bg=self.bg_main, bd=0);
        self.e_tra_tk.pack(side=LEFT, padx=10, ipady=5)
        Button(f_tk, text="Tìm Sách Cần Trả", command=self.tim_sach_tra, bg=self.color_primary, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=20, pady=5).pack(side=LEFT)

        self.tv_tra = ttk.Treeview(self.main_content,
                                   columns=("maphieu", "masach", "tensach", "hantra", "mssv", "ten_dg"),
                                   show="headings", height=6)
        for c, h in [("maphieu", "Mã Phiếu"), ("masach", "Mã Sách"), ("tensach", "Tên Sách"), ("hantra", "Hạn Trả"),
                     ("mssv", "MSSV"), ("ten_dg", "Người mượn")]: self.tv_tra.heading(c, text=h)
        self.tv_tra.pack(fill=BOTH, expand=True, padx=20, pady=10)

        f_xuly = LabelFrame(self.main_content, text="Cập nhật tình trạng & Xác nhận", bg=self.bg_card,
                            font=("Segoe UI", 11, "bold"), fg=self.color_danger)
        f_xuly.pack(fill=X, padx=20, pady=10, ipadx=10, ipady=10)

        self.v_tinhtrang = StringVar(value="Nguyên vẹn")
        Radiobutton(f_xuly, text="Nguyên vẹn (Không phạt)", variable=self.v_tinhtrang, value="Nguyên vẹn",
                    bg=self.bg_card, font=("Segoe UI", 11)).grid(row=0, column=0, sticky=W, padx=20, pady=5)
        Radiobutton(f_xuly, text="Hao mòn tự nhiên (Ghi chú, Không phạt)", variable=self.v_tinhtrang, value="Hao mòn",
                    bg=self.bg_card, font=("Segoe UI", 11)).grid(row=1, column=0, sticky=W, padx=20, pady=5)
        Radiobutton(f_xuly, text="Hư hỏng/Mất sách (TỰ ĐỘNG TẠO PHẠT & KHÓA TÀI KHOẢN)", variable=self.v_tinhtrang,
                    value="Hư hỏng", bg=self.bg_card, fg="red", font=("Segoe UI", 11, "bold")).grid(row=2, column=0,
                                                                                                    sticky=W, padx=20,
                                                                                                    pady=5)

        Button(f_xuly, text="XÁC NHẬN TRẢ SÁCH", command=self.xac_nhan_tra, bg=self.color_danger, fg="white",
               font=("Segoe UI", 12, "bold"), bd=0, padx=30, pady=15).grid(row=0, column=1, rowspan=3, padx=50)

    def tim_sach_tra(self):
        self.tv_tra.delete(*self.tv_tra.get_children())
        tk = self.e_tra_tk.get().strip()
        if not tk: return
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT pm.MaPhieuMuon, s.MaSoSach, s.TenSach, pm.HanTra, pm.MaDinhDanh, CONCAT(dg.Ho, ' ', dg.Ten)
                FROM PHIEU_MUON pm 
                JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon 
                JOIN SACH s ON ct.MaSoSach=s.MaSoSach 
                JOIN DOC_GIA dg ON pm.MaDinhDanh=dg.MaDinhDanh
                WHERE pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL AND (pm.MaPhieuMuon=%s OR pm.MaDinhDanh=%s)
            """, (tk, tk))
            for r in cur.fetchall(): self.tv_tra.insert("", END, values=r)
            conn.close()

    def xac_nhan_tra(self):
        sel = self.tv_tra.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Vui lòng chọn cuốn sách đang trả trên bảng!")

        ma_p, ma_s, hantra, mssv = self.tv_tra.item(sel)['values'][0], self.tv_tra.item(sel)['values'][1], \
        self.tv_tra.item(sel)['values'][3], self.tv_tra.item(sel)['values'][4]
        tt_chon = self.v_tinhtrang.get()
        now = datetime.now()
        hantra_dt = datetime.strptime(hantra, '%Y-%m-%d %H:%M:%S') if isinstance(hantra, str) else hantra

        ly_do_phat = []
        tien_phat = 0

        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT PhiPhatNgay FROM CAU_HINH WHERE Id=1")
                phi_ngay = cur.fetchone()[0]

                if now > hantra_dt:
                    songaytre = (now - hantra_dt).days
                    if songaytre > 0:
                        tien_phat += songaytre * phi_ngay
                        ly_do_phat.append(f"Trễ hạn {songaytre} ngày")

                if tt_chon == "Hư hỏng":
                    tien_phat += phi_ngay * 20
                    ly_do_phat.append("Làm hỏng/Mất sách")

                cur.execute(
                    "UPDATE CHI_TIET_MUON SET NgayTraThucTe=%s, TinhTrangTra=%s WHERE MaPhieuMuon=%s AND MaSoSach=%s",
                    (now, tt_chon, ma_p, ma_s))
                cur.execute("UPDATE SACH SET SoLuongSanSang = SoLuongSanSang + 1 WHERE MaSoSach=%s", (ma_s,))

                cur.execute("SELECT COUNT(*) FROM CHI_TIET_MUON WHERE MaPhieuMuon=%s AND NgayTraThucTe IS NULL",
                            (ma_p,))
                if cur.fetchone()[0] == 0:
                    cur.execute("UPDATE PHIEU_MUON SET TrangThai='Đã trả' WHERE MaPhieuMuon=%s", (ma_p,))

                if tien_phat > 0:
                    chuoi_lydo = " & ".join(ly_do_phat)
                    cur.execute(
                        "INSERT INTO PHIEU_PHAT (MaDinhDanh, MaPhieuMuon, SoTien, LyDo) VALUES (%s, %s, %s, %s)",
                        (mssv, ma_p, tien_phat, chuoi_lydo))
                    cur.execute("UPDATE DOC_GIA SET TrangThai='Khóa' WHERE MaDinhDanh=%s", (mssv,))
                    conn.commit()
                    messagebox.showwarning("Phát hiện Vi Phạm",
                                           f"Sách đã trả nhưng hệ thống phát hiện vi phạm:\n- Lý do: {chuoi_lydo}\n- Tiền phạt: {tien_phat} VNĐ\n\n[!] TÀI KHOẢN ĐỘC GIẢ NÀY ĐÃ BỊ KHÓA TỰ ĐỘNG.")
                else:
                    conn.commit()
                    messagebox.showinfo("Thành công", f"Trả sách thành công.\nTình trạng ghi nhận: {tt_chon}")

                self.tim_sach_tra()
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    # =====================================================
    # UC-16 & UC-17: QUẢN LÝ GIA HẠN & ĐẶT TRƯỚC
    # =====================================================
    def tab_yeucau(self):
        self.clear_main()
        Label(self.main_content, text="⏳ XỬ LÝ YÊU CẦU GIA HẠN & ĐẶT TRƯỚC", font=("Segoe UI", 18, "bold"),
              bg=self.bg_main, fg=self.text_main).pack(anchor=W, padx=20, pady=(0, 10))

        nb = ttk.Notebook(self.main_content)
        nb.pack(fill=BOTH, expand=True, padx=20)

        t_gh = Frame(nb, bg=self.bg_card);
        nb.add(t_gh, text="Đơn Xin Gia Hạn")
        self.tv_gh = ttk.Treeview(t_gh, columns=("id", "phieu", "sach", "mssv", "ngay", "tt"), show="headings",
                                  height=8)
        for c, h in [("id", "Mã GH"), ("phieu", "Mã Phiếu"), ("sach", "Mã Sách"), ("mssv", "MSSV"),
                     ("ngay", "Số ngày xin"), ("tt", "Trạng thái")]: self.tv_gh.heading(c, text=h)
        self.tv_gh.pack(fill=BOTH, expand=True, pady=10, padx=10)

        f_b = Frame(t_gh, bg=self.bg_card);
        f_b.pack(pady=10)
        Button(f_b, text="Kiểm Tra & Phê duyệt (+7 ngày)", command=self.duyet_gh, bg=self.color_success, fg="white",
               bd=0, font=("Segoe UI", 11, "bold"), padx=20, pady=10).pack(side=LEFT, padx=10)
        Button(f_b, text="Từ chối Gia Hạn", command=self.tu_choi_gh, bg=self.color_danger, fg="white", bd=0,
               font=("Segoe UI", 11, "bold"), padx=20, pady=10).pack(side=LEFT)

        t_dt = Frame(nb, bg=self.bg_card);
        nb.add(t_dt, text="Hàng Đợi Đặt Trước")
        self.tv_dt = ttk.Treeview(t_dt, columns=("id", "mssv", "sach", "ngay", "tt"), show="headings", height=8)
        for c, h in [("id", "Mã Yêu Cầu"), ("mssv", "MSSV"), ("sach", "Mã Sách"), ("ngay", "Ngày Đặt"),
                     ("tt", "Trạng Thái")]: self.tv_dt.heading(c, text=h)
        self.tv_dt.pack(fill=BOTH, expand=True, pady=10, padx=10)

        f_b2 = Frame(t_dt, bg=self.bg_card);
        f_b2.pack(pady=10)
        Button(f_b2, text="Có Sách Trả Về -> Duyệt Chuyển Sách", command=self.hoan_thanh_dt, bg=self.color_primary,
               fg="white", font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT, padx=10)
        Button(f_b2, text="Hủy (Quá hạn 24h không lấy)", command=self.huy_dt, bg=self.color_danger, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT)

        self.load_yeucau()

    def load_yeucau(self):
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            self.tv_gh.delete(*self.tv_gh.get_children())
            cur.execute(
                "SELECT gh.MaGiaHan, gh.MaPhieuMuon, ct.MaSoSach, pm.MaDinhDanh, gh.SoNgayXin, gh.TrangThai FROM GIA_HAN gh JOIN PHIEU_MUON pm ON gh.MaPhieuMuon=pm.MaPhieuMuon JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon WHERE gh.TrangThai='Chờ duyệt'")
            for r in cur.fetchall(): self.tv_gh.insert("", END, values=r)

            self.tv_dt.delete(*self.tv_dt.get_children())
            cur.execute(
                "SELECT MaDatTruoc, MaDinhDanh, MaSoSach, NgayDat, TrangThai FROM DAT_TRUOC WHERE TrangThai='Đang chờ' ORDER BY NgayDat ASC")
            for r in cur.fetchall(): self.tv_dt.insert("", END, values=r)
            conn.close()

    def duyet_gh(self):
        sel = self.tv_gh.focus()
        if not sel: return
        magh, maphieu, masach = self.tv_gh.item(sel)['values'][0], self.tv_gh.item(sel)['values'][1], \
        self.tv_gh.item(sel)['values'][2]

        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT COUNT(*) FROM DAT_TRUOC WHERE MaSoSach=%s AND TrangThai='Đang chờ'", (masach,))
                if cur.fetchone()[0] > 0:
                    messagebox.showerror("Từ chối tự động",
                                         "KHÔNG THỂ GIA HẠN!\nCuốn sách này đang có độc giả khác xếp hàng đặt trước. Vui lòng bấm 'Từ chối' để thu hồi sách.")
                    return

                cur.execute("UPDATE GIA_HAN SET TrangThai='Đã duyệt' WHERE MaGiaHan=%s", (magh,))
                cur.execute("UPDATE PHIEU_MUON SET HanTra = DATE_ADD(HanTra, INTERVAL 7 DAY) WHERE MaPhieuMuon=%s",
                            (maphieu,))
                conn.commit();
                self.load_yeucau();
                messagebox.showinfo("Thành công", "Đã duyệt gia hạn thêm 7 ngày!")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def tu_choi_gh(self):
        sel = self.tv_gh.focus()
        if sel:
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE GIA_HAN SET TrangThai='Từ chối' WHERE MaGiaHan=%s",
                            (self.tv_gh.item(sel)['values'][0],))
                conn.commit();
                conn.close();
                self.load_yeucau()

    def hoan_thanh_dt(self):
        sel = self.tv_dt.focus()
        if sel:
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE DAT_TRUOC SET TrangThai='Đang giữ sách' WHERE MaDatTruoc=%s",
                            (self.tv_dt.item(sel)['values'][0],))
                conn.commit();
                conn.close();
                self.load_yeucau()
                messagebox.showinfo("Thông báo", "Đã gửi thông báo hẹn độc giả đến nhận sách trong 24 giờ!")

    def huy_dt(self):
        sel = self.tv_dt.focus()
        if sel:
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE DAT_TRUOC SET TrangThai='Đã hủy' WHERE MaDatTruoc=%s",
                            (self.tv_dt.item(sel)['values'][0],))
                conn.commit();
                conn.close();
                self.load_yeucau()

    # =====================================================
    # UC-18: QUẢN LÝ VI PHẠM & PHÍ PHẠT
    # =====================================================
    def tab_phiphat(self):
        self.clear_main()
        Label(self.main_content, text="⚠️ QUẢN LÝ VI PHẠM & PHÍ PHẠT", font=("Segoe UI", 18, "bold"), bg=self.bg_main,
              fg=self.color_danger).pack(anchor=W, padx=20, pady=(0, 10))
        self.tv_phat = ttk.Treeview(self.main_content, columns=("maphat", "mssv", "tien", "lydo", "tt"),
                                    show="headings", height=12)
        for c, h in [("maphat", "Mã Phạt"), ("mssv", "MSSV"), ("tien", "Số Tiền Nợ"), ("lydo", "Lý do vi phạm"),
                     ("tt", "Trạng thái")]: self.tv_phat.heading(c, text=h)
        self.tv_phat.pack(fill=BOTH, expand=True, padx=20, pady=10)

        Button(self.main_content, text="Xác nhận Sinh viên nộp Tiền mặt", command=self.thu_tien, bg=self.color_success,
               fg="white", font=("Segoe UI", 12, "bold"), bd=0, padx=20, pady=10).pack(pady=10)

        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT MaPhieuPhat, MaDinhDanh, SoTien, LyDo, TrangThai FROM PHIEU_PHAT WHERE TrangThai='Chưa thanh toán'")
            for r in cur.fetchall(): self.tv_phat.insert("", END, values=r)
            conn.close()

    def thu_tien(self):
        sel = self.tv_phat.focus()
        if sel:
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE PHIEU_PHAT SET TrangThai='Đã thanh toán' WHERE MaPhieuPhat=%s",
                            (self.tv_phat.item(sel)['values'][0],))
                cur.execute("UPDATE DOC_GIA SET TrangThai='Hoạt động' WHERE MaDinhDanh=%s",
                            (self.tv_phat.item(sel)['values'][1],))
                conn.commit();
                conn.close();
                self.tab_phiphat()
                messagebox.showinfo("Thành công", "Đã thu tiền và MỞ KHÓA lại tài khoản cho Độc giả!")

    # =====================================================
    # UC-19: BÁO CÁO THỐNG KÊ
    # =====================================================
    def tab_baocao(self):
        self.clear_main()
        Label(self.main_content, text="📊 BÁO CÁO & THỐNG KÊ", font=("Segoe UI", 22, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(anchor=W, padx=20, pady=15)

        f_top = Frame(self.main_content, bg=self.bg_main);
        f_top.pack(fill=X, padx=20)

        f_dash = Frame(f_top, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_dash.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10), pady=10)
        Label(f_dash, text="TỔNG QUAN THU TIỀN PHẠT", font=("Segoe UI", 12, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(pady=10)

        self.tv_tk = ttk.Treeview(f_dash, columns=("tt", "tongtien", "soluong"), show="headings", height=3)
        for c, h in [("tt", "Trạng Thái"), ("tongtien", "Tổng Tiền (VNĐ)"),
                     ("soluong", "Số Lượng Phiếu")]: self.tv_tk.heading(c, text=h)
        self.tv_tk.pack(fill=X, padx=20, pady=10)

        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT TrangThai, SUM(SoTien), COUNT(MaPhieuPhat) FROM PHIEU_PHAT GROUP BY TrangThai")
            for r in cur.fetchall(): self.tv_tk.insert("", END, values=r)
            conn.close()

        f_export = Frame(f_top, bg=self.bg_card, highlightbackground="#D5D8DC", highlightthickness=1)
        f_export.pack(side=RIGHT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
        Label(f_export, text="TRÍCH XUẤT DỮ LIỆU", font=("Segoe UI", 12, "bold"), bg=self.bg_card,
              fg=self.text_main).pack(pady=10)

        Label(f_export, text="Chọn loại báo cáo:", bg=self.bg_card).pack(pady=5)
        self.cb_bc = ttk.Combobox(f_export,
                                  values=["1. Báo cáo Doanh thu tiền phạt", "2. Báo cáo Danh sách Sách trong kho",
                                          "3. Báo cáo Sách đang được mượn"], state="readonly", width=40)
        self.cb_bc.current(0)
        self.cb_bc.pack(pady=5)

        Button(f_export, text="Tải xuống CSV / Excel", command=self.xuat_csv, bg=self.color_primary, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=25, pady=10, cursor="hand2").pack(pady=15)

    def xuat_csv(self):
        loai = self.cb_bc.get()
        conn = self.db_connect()
        if not conn: return

        try:
            cur = conn.cursor()
            if "tiền phạt" in loai:
                cur.execute("SELECT MaPhieuPhat, MaDinhDanh, SoTien, LyDo, TrangThai FROM PHIEU_PHAT")
                header = "MaPhat,MSSV,SoTien,LyDo,TrangThai\n"
            elif "trong kho" in loai:
                cur.execute("SELECT MaSoSach, TenSach, SoLuongTong, SoLuongSanSang, ViTriKe FROM SACH")
                header = "MaSach,TenSach,TongSoLuong,SanSang,ViTri\n"
            else:
                cur.execute(
                    "SELECT MaPhieuMuon, MaDinhDanh, HanTra, TrangThai FROM PHIEU_MUON WHERE TrangThai='Đang mượn'")
                header = "MaPhieu,MSSV,HanTra,TrangThai\n"

            rows = cur.fetchall()
            if not rows: return messagebox.showinfo("Trống", "Không có dữ liệu để xuất!")

            filepath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")],
                                                    title="Lưu báo cáo")
            if not filepath: return

            with open(filepath, "w", encoding="utf-8-sig") as f:
                f.write(header)
                for r in rows: f.write(",".join([str(x) for x in r]) + "\n")
            messagebox.showinfo("Thành công", f"Đã xuất báo cáo thành công tại:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))
        finally:
            conn.close()

    # =====================================================
    # UC-23: QUẢN LÝ TÀI KHOẢN CÁ NHÂN ADMIN
    # =====================================================
    def tab_canhan(self):
        self.clear_main()
        Label(self.main_content, text="👤 THÔNG TIN CÁ NHÂN (ADMIN)", font=("Segoe UI", 20, "bold"), bg=self.bg_main,
              fg=self.text_main).pack(pady=20, anchor=W, padx=30)
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT MaQuanLy, HoTen, Email FROM QUAN_LY WHERE MaQuanLy=%s", (self.ma_nv,))
            row = cur.fetchone();
            conn.close()
            if row:
                card = Frame(self.main_content, bg=self.bg_card, highlightbackground="#E5E7EB", highlightthickness=1,
                             padx=40, pady=30)
                card.pack(pady=10, anchor=W, padx=30)
                self.entries = {}
                labels = ["Mã Quản Lý:", "Họ và Tên:", "Email:"]
                for i, text in enumerate(labels):
                    Label(card, text=text, font=("Segoe UI", 11, "bold"), bg=self.bg_card, fg=self.text_main).grid(
                        row=i, column=0, padx=20, pady=10, sticky="w")
                    ent = Entry(card, font=("Segoe UI", 11), width=35, bg=self.bg_main, bd=0);
                    ent.grid(row=i, column=1, pady=10, ipady=8)
                    ent.insert(0, str(row[i]))
                    if i in [0]: ent.config(state="readonly")
                    self.entries[text] = ent

                f_btn = Frame(self.main_content, bg=self.bg_main);
                f_btn.pack(pady=10, anchor=W, padx=30)
                Button(f_btn, text="Cập nhật Email/Họ Tên", command=self.cap_nhat_tt_canhan, bg=self.color_success,
                       fg="white", font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT, padx=10)
                Button(f_btn, text="Đổi Mật Khẩu", command=self.popup_doi_mk, bg=self.color_primary, fg="white",
                       font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT, padx=10)

    def cap_nhat_tt_canhan(self):
        hoten, email = self.entries["Họ và Tên:"].get().strip(), self.entries["Email:"].get().strip()
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE QUAN_LY SET HoTen=%s, Email=%s WHERE MaQuanLy=%s", (hoten, email, self.ma_nv))
            conn.commit();
            conn.close()
            messagebox.showinfo("Thành công", "Đã cập nhật hồ sơ cá nhân Admin!")

    def popup_doi_mk(self):
        top = Toplevel(self.root)
        top.title("Đổi Mật Khẩu Admin")
        top.geometry("350x250")
        top.config(bg=self.bg_card)
        top.grab_set()

        Label(top, text="Mật khẩu cũ:", bg=self.bg_card, font=("Segoe UI", 9, "bold")).pack(anchor=W, padx=30,
                                                                                            pady=(20, 2))
        e_old = Entry(top, show="•", font=("Segoe UI", 11), bg=self.bg_main, bd=0);
        e_old.pack(fill=X, padx=30, ipady=5)

        Label(top, text="Mật khẩu mới:", bg=self.bg_card, font=("Segoe UI", 9, "bold")).pack(anchor=W, padx=30,
                                                                                             pady=(10, 2))
        e_new = Entry(top, show="•", font=("Segoe UI", 11), bg=self.bg_main, bd=0);
        e_new.pack(fill=X, padx=30, ipady=5)

        def xac_nhan():
            old_pass = e_old.get().strip()
            new_pass = e_new.get().strip()
            if not old_pass or not new_pass: return messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ!")

            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("SELECT MatKhau FROM QUAN_LY WHERE MaQuanLy=%s", (self.ma_nv,))
                if cur.fetchone()[0] != old_pass:
                    conn.close();
                    return messagebox.showerror("Lỗi", "Mật khẩu cũ không chính xác!")

                cur.execute("UPDATE QUAN_LY SET MatKhau=%s WHERE MaQuanLy=%s", (new_pass, self.ma_nv))
                conn.commit();
                conn.close()
                top.destroy()
                messagebox.showinfo("Thành công", "Đổi mật khẩu thành công!")

        Button(top, text="Xác nhận đổi", command=xac_nhan, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, pady=8).pack(fill=X, padx=30, pady=20)


if __name__ == "__main__":
    root = Tk()
    ma = sys.argv[1] if len(sys.argv) > 1 else "admin"
    app = AppQuanLy(root, ma)
    root.mainloop()