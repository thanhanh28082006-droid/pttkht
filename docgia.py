import sys
import os
import time
import mysql.connector
from datetime import datetime, timedelta
from tkinter import *
from tkinter import ttk
from tkinter import messagebox


class AppDocGia:
    def __init__(self, root, ma_docgia):
        self.root = root
        self.ma_docgia = ma_docgia
        self.root.title(f"UTH LIBRARY - ĐỘC GIẢ [{ma_docgia}]")
        self.root.state("zoomed")

        # =====================================================
        # BẢNG MÀU CHUẨN THIẾT KẾ UTH LIBRARY
        # =====================================================
        self.bg_app = "#F3F4F6"
        self.bg_sidebar = "#FFFFFF"
        self.color_primary = "#1B64F2"
        self.text_main = "#111827"
        self.text_sub = "#6B7280"
        self.color_danger = "#E02424"
        self.color_success = "#057A55"
        self.color_warning = "#D97706"
        self.color_hover = "#E1EFFE"

        self.root.config(bg=self.bg_app)
        self.setup_style()
        self.get_user_info()
        self.build_layout()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=self.bg_sidebar, foreground=self.text_main, rowheight=35,
                        font=("Segoe UI", 10), borderwidth=0)
        style.configure("Treeview.Heading", background="#E5E7EB", foreground=self.text_main,
                        font=("Segoe UI", 10, "bold"), borderwidth=0)
        style.map("Treeview", background=[('selected', self.color_hover)],
                  foreground=[('selected', self.color_primary)])
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[15, 8])

    def db_connect(self):
        try:
            return mysql.connector.connect(host="localhost", user="root", passwd="", database="ltud")
        except Exception as e:
            messagebox.showerror("Lỗi CSDL", str(e));
            return None

    def get_user_info(self):
        self.user_name = "Độc giả"
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT Ho, Ten FROM DOC_GIA WHERE MaDinhDanh=%s", (self.ma_docgia,))
            row = cur.fetchone()
            if row: self.user_name = f"{row[0]} {row[1]}"
            conn.close()

    def clear_main(self):
        for widget in self.main_content.winfo_children(): widget.destroy()

    def dang_xuat(self):
        self.root.destroy()
        os.system("python dangnhapp.py")

    # =====================================================
    # LAYOUT CHÍNH (SIDEBAR + TOPBAR + MAIN)
    # =====================================================
    def build_layout(self):
        self.sidebar = Frame(self.root, bg=self.bg_sidebar, width=280)
        self.sidebar.pack(side=LEFT, fill=Y)
        self.sidebar.pack_propagate(False)

        f_logo = Frame(self.sidebar, bg=self.bg_sidebar)
        f_logo.pack(fill=X, pady=(20, 20))
        Label(f_logo, text="UTH", font=("Segoe UI", 28, "bold"), fg=self.color_primary, bg=self.bg_sidebar).pack()
        Label(f_logo, text="L I B R A R Y", font=("Segoe UI", 10, "bold"), fg=self.text_main, bg=self.bg_sidebar).pack()
        Frame(self.sidebar, bg="#E5E7EB", height=1).pack(fill=X, padx=15, pady=(0, 20))

        self.build_sidebar_menu()

        self.right_container = Frame(self.root, bg=self.bg_app)
        self.right_container.pack(side=RIGHT, fill=BOTH, expand=True)

        self.topbar = Frame(self.right_container, bg=self.bg_sidebar, height=70)
        self.topbar.pack(fill=X)
        self.topbar.pack_propagate(False)

        f_search_top = Frame(self.topbar, bg=self.bg_sidebar)
        f_search_top.pack(side=LEFT, padx=30, pady=15)
        Label(f_search_top, text="🔍", bg=self.bg_sidebar, fg=self.text_sub).pack(side=LEFT)
        self.txt_global_search = Entry(f_search_top, width=40, font=("Segoe UI", 11), bd=0, bg=self.bg_sidebar,
                                       fg=self.text_main)
        self.txt_global_search.insert(0, "Tìm kiếm sách, tác giả, ISBN...")
        self.txt_global_search.pack(side=LEFT, padx=10)
        Button(f_search_top, text="Tìm kiếm", bg=self.color_primary, fg="white", bd=0, font=("Segoe UI", 10, "bold"),
               cursor="hand2", command=self.tab_tracuu).pack(side=LEFT, ipadx=10, ipady=3)

        f_user = Frame(self.topbar, bg=self.bg_sidebar)
        f_user.pack(side=RIGHT, padx=30, pady=15)
        Label(f_user, text="🔔", font=("Segoe UI", 14), bg=self.bg_sidebar, fg=self.text_sub).pack(side=LEFT, padx=15)
        Label(f_user, text="👤", font=("Segoe UI", 18), bg=self.bg_sidebar, fg=self.color_primary).pack(side=LEFT)
        f_name = Frame(f_user, bg=self.bg_sidebar);
        f_name.pack(side=LEFT, padx=10)
        Label(f_name, text=self.user_name, font=("Segoe UI", 10, "bold"), bg=self.bg_sidebar, fg=self.text_main).pack(
            anchor=W)
        Label(f_name, text="Tài khoản Độc giả", font=("Segoe UI", 9), bg=self.bg_sidebar, fg=self.text_sub).pack(
            anchor=W)

        self.main_content = Frame(self.right_container, bg=self.bg_app)
        self.main_content.pack(fill=BOTH, expand=True)

        self.tab_tongquan()

    def build_sidebar_menu(self):
        def create_category(title, pad_top=25):
            Label(self.sidebar, text=title, font=("Segoe UI", 9, "bold"), fg=self.text_sub, bg=self.bg_sidebar).pack(
                anchor=W, padx=20, pady=(pad_top, 5))

        def create_btn(icon, text, cmd, is_active=False):
            bg_color = self.color_hover if is_active else self.bg_sidebar
            fg_color = self.color_primary if is_active else self.text_main
            btn = Button(self.sidebar, text=f"  {icon}   {text}", command=cmd,
                         font=("Segoe UI", 10, "bold" if is_active else "normal"), bg=bg_color, fg=fg_color,
                         activebackground=self.color_hover, activeforeground=self.color_primary, relief=FLAT, bd=0,
                         anchor="w", padx=20, pady=12, cursor="hand2")
            btn.pack(fill=X, padx=10, pady=4)
            return btn

        create_category("TRANG CHỦ", pad_top=0)
        create_btn("🏠", "Tổng quan", self.tab_tongquan, True)

        create_category("THƯ VIỆN SÁCH", pad_top=35)
        create_btn("🔍", "Tra cứu sách", self.tab_tracuu)

        create_category("QUẢN LÝ CÁ NHÂN", pad_top=35)
        create_btn("📚", "Mượn & Đặt trước sách", self.tab_theodoi)  # ĐÃ ĐỔI TÊN MENU
        create_btn("📜", "Lịch sử giao dịch", self.tab_lichsu)
        create_btn("💰", "Phí phạt", self.tab_phiphat)
        create_btn("👤", "Thông tin cá nhân", self.tab_canhan)

        Frame(self.sidebar, bg=self.bg_sidebar).pack(fill=BOTH, expand=True)

        Frame(self.sidebar, bg="#E5E7EB", height=1).pack(fill=X, padx=15, pady=10)
        create_btn("🚪", "Đăng xuất tài khoản", self.dang_xuat)

    # =====================================================
    # DASHBOARD
    # =====================================================
    def tab_tongquan(self):
        self.clear_main()
        stats = {"dang_muon": 0, "qua_han": 0, "dat_truoc": 0, "tien_phat": 0}
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            try:
                cur.execute(
                    "SELECT COUNT(*) FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon WHERE pm.MaDinhDanh=%s AND pm.TrangThai IN ('Chờ duyệt', 'Đang mượn') AND ct.NgayTraThucTe IS NULL",
                    (self.ma_docgia,))
                stats["dang_muon"] = cur.fetchone()[0]
                cur.execute(
                    "SELECT COUNT(*) FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon WHERE pm.MaDinhDanh=%s AND pm.HanTra < NOW() AND pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL",
                    (self.ma_docgia,))
                stats["qua_han"] = cur.fetchone()[0]
                cur.execute("SELECT COUNT(*) FROM DAT_TRUOC WHERE MaDinhDanh=%s AND TrangThai='Đang chờ'",
                            (self.ma_docgia,))
                stats["dat_truoc"] = cur.fetchone()[0]
                cur.execute(
                    "SELECT IFNULL(SUM(SoTien),0) FROM PHIEU_PHAT WHERE MaDinhDanh=%s AND TrangThai='Chưa thanh toán'",
                    (self.ma_docgia,))
                stats["tien_phat"] = cur.fetchone()[0]
            except:
                pass
            finally:
                conn.close()

        f_banner = Frame(self.main_content, bg=self.color_primary, height=180)
        f_banner.pack(fill=X, padx=30, pady=(20, 0))
        f_banner.pack_propagate(False)
        Label(f_banner, text=f"Chào mừng, {self.user_name}!", font=("Segoe UI", 22, "bold"), bg=self.color_primary,
              fg="white").place(x=30, y=20)
        Label(f_banner, text="Đến với hệ thống thư viện UTH", font=("Segoe UI", 12), bg=self.color_primary,
              fg="#E1EFFE").place(x=30, y=60)
        Label(f_banner, text="“Đọc sách hôm nay, thành công ngày mai”", font=("Segoe UI", 11, "italic"),
              bg=self.color_primary, fg="white").place(x=30, y=100)

        f_stats = Frame(self.main_content, bg=self.bg_sidebar, height=80, highlightbackground="#E5E7EB",
                        highlightthickness=1)
        f_stats.place(x=50, y=160, relwidth=0.9, width=-40)

        def create_stat(parent, icon, title, val, is_red=False):
            f = Frame(parent, bg=self.bg_sidebar);
            f.pack(side=LEFT, expand=True, fill=BOTH)
            Label(f, text=icon, font=("Segoe UI", 16), bg=self.bg_sidebar).pack(side=LEFT, padx=15)
            f_text = Frame(f, bg=self.bg_sidebar);
            f_text.pack(side=LEFT, pady=15)
            Label(f_text, text=title, font=("Segoe UI", 9), fg=self.text_sub, bg=self.bg_sidebar).pack(anchor=W)
            Label(f_text, text=val, font=("Segoe UI", 16, "bold"), fg=self.color_danger if is_red else self.text_main,
                  bg=self.bg_sidebar).pack(anchor=W)

        create_stat(f_stats, "📖", "Sách đang mượn", stats["dang_muon"])
        create_stat(f_stats, "⏰", "Sách quá hạn", stats["qua_han"], is_red=True)
        create_stat(f_stats, "👤", "Sách đặt trước", stats["dat_truoc"])
        create_stat(f_stats, "💲", "Phí phạt", f"{stats['tien_phat']:,} VNĐ", is_red=True)

        f_cols = Frame(self.main_content, bg=self.bg_app)
        f_cols.pack(fill=BOTH, expand=True, padx=30, pady=(70, 0))

        col1 = Frame(f_cols, bg=self.bg_sidebar, highlightbackground="#E5E7EB", highlightthickness=1)
        col1.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
        Label(col1, text="SÁCH ĐANG MƯỢN", font=("Segoe UI", 11, "bold"), fg=self.text_main, bg=self.bg_sidebar).pack(
            anchor=W, padx=20, pady=15)

        col2 = Frame(f_cols, bg=self.bg_sidebar, highlightbackground="#E5E7EB", highlightthickness=1)
        col2.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
        Label(col2, text="LỊCH SỬ MƯỢN GẦN ĐÂY", font=("Segoe UI", 11, "bold"), fg=self.text_main,
              bg=self.bg_sidebar).pack(anchor=W, padx=20, pady=15)

        col3 = Frame(f_cols, bg=self.bg_sidebar, highlightbackground="#E5E7EB", highlightthickness=1)
        col3.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0))
        Label(col3, text="THÔNG BÁO", font=("Segoe UI", 11, "bold"), fg=self.text_main, bg=self.bg_sidebar).pack(
            anchor=W, padx=20, pady=15)

        def add_noti(parent, title, desc, date, icon):
            f = Frame(parent, bg=self.bg_sidebar);
            f.pack(fill=X, padx=20, pady=10)
            Label(f, text=icon, font=("Segoe UI", 16), bg=self.bg_sidebar).pack(side=LEFT, anchor=N, padx=(0, 10))
            f_t = Frame(f, bg=self.bg_sidebar);
            f_t.pack(side=LEFT, fill=X)
            Label(f_t, text=title, font=("Segoe UI", 10, "bold"), fg=self.text_main, bg=self.bg_sidebar).pack(anchor=W)
            Label(f_t, text=desc, font=("Segoe UI", 9), fg=self.text_sub, bg=self.bg_sidebar, wraplength=200,
                  justify=LEFT).pack(anchor=W)
            Label(f_t, text=date, font=("Segoe UI", 8), fg="#9CA3AF", bg=self.bg_sidebar).pack(anchor=W, pady=(5, 0))

        if stats['qua_han'] > 0:
            add_noti(col3, "Sách quá hạn", "Bạn có sách đã trễ hạn trả.", "Hôm nay", "⚠️")
        elif stats['tien_phat'] > 0:
            add_noti(col3, "Phiếu phạt mới", "Bạn có khoản phí phạt chưa thanh toán.", "Hôm nay", "💲")
        else:
            add_noti(col3, "Hệ thống", "Không có thông báo mới.", "Hôm nay", "✅")

        Label(self.main_content, text="DỊCH VỤ NHANH", font=("Segoe UI", 11, "bold"), fg=self.text_main,
              bg=self.bg_app).pack(anchor=W, padx=30, pady=(20, 10))
        f_quick = Frame(self.main_content, bg=self.bg_app)
        f_quick.pack(fill=X, padx=30, pady=(0, 20))

        def quick_card(parent, icon, title, cmd):
            btn = Button(parent, text=f"{icon}  {title}", command=cmd, font=("Segoe UI", 10, "bold"),
                         bg=self.bg_sidebar, fg=self.text_main, activebackground=self.color_hover, relief=FLAT,
                         highlightbackground="#E5E7EB", highlightthickness=1, pady=15, cursor="hand2")
            btn.pack(side=LEFT, expand=True, fill=X, padx=5)

        quick_card(f_quick, "📖", "Tra cứu sách", self.tab_tracuu)
        quick_card(f_quick, "📅", "Sách đang mượn", self.tab_theodoi)
        quick_card(f_quick, "📜", "Lịch sử giao dịch", self.tab_lichsu)
        quick_card(f_quick, "💲", "Thanh toán Phí phạt", self.tab_phiphat)

    # =====================================================
    # UC-03 & UC-04 & UC-05: TRA CỨU, MƯỢN SÁCH, ĐẶT TRƯỚC
    # =====================================================
    def tab_tracuu(self):
        self.clear_main()
        Label(self.main_content, text="🔍 TRA CỨU SÁCH", font=("Segoe UI", 20, "bold"), bg=self.bg_app,
              fg=self.text_main).pack(pady=20, anchor=W, padx=30)

        f_search = Frame(self.main_content, bg=self.bg_sidebar, highlightbackground="#E5E7EB", highlightthickness=1)
        f_search.pack(fill=X, padx=30, pady=5, ipadx=10, ipady=10)

        Label(f_search, text="Từ khóa (Tên sách/Mã ISBN):", bg=self.bg_sidebar, font=("Segoe UI", 10)).pack(side=LEFT,
                                                                                                            padx=(15,
                                                                                                                  5))
        self.txt_key = Entry(f_search, width=25, font=("Segoe UI", 11), bg=self.bg_app, bd=0);
        self.txt_key.pack(side=LEFT, ipady=5, padx=5)

        Label(f_search, text="Tác giả/NXB:", bg=self.bg_sidebar, font=("Segoe UI", 10)).pack(side=LEFT, padx=(15, 5))
        self.txt_tg = Entry(f_search, width=20, font=("Segoe UI", 11), bg=self.bg_app, bd=0);
        self.txt_tg.pack(side=LEFT, ipady=5, padx=5)

        Button(f_search, text="Tìm kiếm", command=self.load_sach, bg=self.color_primary, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=20, cursor="hand2").pack(side=LEFT, padx=20)

        self.tv_sach = ttk.Treeview(self.main_content, columns=("ma", "ten", "nxb", "sl", "tt", "vitri"),
                                    show="headings", height=10)
        for c, h in [("ma", "Mã Sách"), ("ten", "Tên Sách"), ("nxb", "Tác giả / NXB"), ("sl", "Sẵn Sàng"),
                     ("tt", "Tình Trạng"), ("vitri", "Vị Trí Kệ")]: self.tv_sach.heading(c, text=h)
        self.tv_sach.column("vitri", width=0, stretch=NO)
        self.tv_sach.pack(fill=BOTH, expand=True, padx=30, pady=15)

        f_btn = Frame(self.main_content, bg=self.bg_app);
        f_btn.pack(pady=10)
        Button(f_btn, text="XEM CHI TIẾT SÁCH", command=self.xem_chi_tiet, bg="#4B5563", fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=8, cursor="hand2").pack(side=LEFT, padx=10)
        Button(f_btn, text="GỬI YÊU CẦU MƯỢN", command=self.muon_sach, bg=self.color_success, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=8, cursor="hand2").pack(side=LEFT, padx=10)
        Button(f_btn, text="ĐẶT TRƯỚC (Khi hết sách)", command=self.dat_truoc, bg=self.color_warning, fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=8, cursor="hand2").pack(side=LEFT, padx=10)

        self.load_sach()

    def load_sach(self):
        self.tv_sach.delete(*self.tv_sach.get_children())
        key = self.txt_key.get() if hasattr(self, 'txt_key') else ""
        tg = self.txt_tg.get() if hasattr(self, 'txt_tg') else ""
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT MaSoSach, TenSach, MaNXB, SoLuongSanSang, ViTriKe FROM SACH WHERE (TenSach LIKE %s OR MaSoSach LIKE %s) AND MaNXB LIKE %s",
                (f"%{key}%", f"%{key}%", f"%{tg}%"))
            rows = cur.fetchall()
            if not rows and (key or tg):
                messagebox.showinfo("Thông báo", "Không tìm thấy sách phù hợp, vui lòng thử lại từ khóa khác!")
            for r in rows:
                tt = "🟢 Sẵn sàng" if int(r[3]) > 0 else "🔴 Đang mượn"
                ten_sach = f"📘 {r[1]}"
                self.tv_sach.insert("", END, values=(r[0], ten_sach, r[2], r[3], tt, r[4]))
            conn.close()

    def xem_chi_tiet(self):
        sel = self.tv_sach.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Chọn sách để xem chi tiết!")
        item = self.tv_sach.item(sel)['values']
        ten_sach_sach = item[1].replace("📘 ", "")
        msg = f"📚 THÔNG TIN SÁCH CHI TIẾT\n\n- Tên sách: {ten_sach_sach}\n- Mã ISBN: {item[0]}\n- Tác giả/NXB: {item[2]}\n- Vị trí kệ: {item[5]}\n- Số lượng sẵn sàng: {item[3]}\n- Tình trạng: {item[4]}"
        messagebox.showinfo("Chi tiết sách", msg)

    def muon_sach(self):
        sel = self.tv_sach.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Chọn sách cần mượn!")
        ma_sach, sl_san = self.tv_sach.item(sel)['values'][0], int(self.tv_sach.item(sel)['values'][3])
        if sl_san <= 0: return messagebox.showerror("Hết sách", "Sách đã hết, vui lòng bấm ĐẶT TRƯỚC SÁCH!")

        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT TrangThai FROM DOC_GIA WHERE MaDinhDanh=%s", (self.ma_docgia,))
                if cur.fetchone()[0] == "Khóa": return messagebox.showerror("Từ chối", "Tài khoản bị khóa do nợ phạt!")

                cur.execute("SELECT MaxSachMuon FROM CAU_HINH WHERE Id=1")
                max_sach_row = cur.fetchone()
                max_sach = max_sach_row[0] if max_sach_row else 5

                cur.execute(
                    "SELECT COUNT(*) FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon=ct.MaPhieuMuon WHERE pm.MaDinhDanh=%s AND pm.TrangThai IN ('Chờ duyệt', 'Đang mượn') AND ct.NgayTraThucTe IS NULL",
                    (self.ma_docgia,))
                dang_muon = cur.fetchone()[0]
                if dang_muon >= max_sach:
                    return messagebox.showerror("Từ chối",
                                                f"Bạn đã đạt giới hạn mượn tối đa {max_sach} cuốn sách theo quy định!")

                ma_phieu = "PM" + str(int(time.time()))
                cur.execute("INSERT INTO PHIEU_MUON(MaPhieuMuon, MaDinhDanh, TrangThai) VALUES (%s, %s, 'Chờ duyệt')",
                            (ma_phieu, self.ma_docgia))
                cur.execute("INSERT INTO CHI_TIET_MUON(MaPhieuMuon, MaSoSach) VALUES (%s, %s)", (ma_phieu, ma_sach))
                cur.execute("UPDATE SACH SET SoLuongSanSang = SoLuongSanSang - 1 WHERE MaSoSach=%s", (ma_sach,))
                conn.commit()
                messagebox.showinfo("Thành công", f"Gửi yêu cầu mượn thành công!\nMã phiếu: {ma_phieu}");
                self.load_sach()
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    # Nâng cấp UC-05: POPUP ĐẶT TRƯỚC CÓ XÁC NHẬN / HỦY BỎ
    def dat_truoc(self):
        sel = self.tv_sach.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Chọn sách để đặt trước!")
        ma_sach, ten_sach_raw, tt = self.tv_sach.item(sel)['values'][0], self.tv_sach.item(sel)['values'][1], \
        self.tv_sach.item(sel)['values'][4]
        if tt == "🟢 Sẵn sàng": return messagebox.showinfo("Thông báo",
                                                          "Sách đang sẵn sàng, bạn hãy nhấn MƯỢN SÁCH trực tiếp!")

        ten_sach_clean = str(ten_sach_raw).replace("📘 ", "")

        # Tạo Popup xác nhận
        top = Toplevel(self.root)
        top.title("Xác nhận Đặt trước sách")
        top.geometry("450x250")
        top.config(bg=self.bg_sidebar)
        top.grab_set()

        Label(top, text="XÁC NHẬN ĐẶT TRƯỚC SÁCH", font=("Segoe UI", 14, "bold"), bg=self.bg_sidebar,
              fg=self.color_primary).pack(pady=(20, 10))
        Label(top, text=f"Cuốn sách: {ten_sach_clean}", font=("Segoe UI", 11, "bold"), bg=self.bg_sidebar,
              fg=self.text_main).pack(pady=5)
        Label(top, text="Sách hiện đã hết. Yêu cầu của bạn sẽ được\nđưa vào danh sách chờ hệ thống.",
              font=("Segoe UI", 10, "italic"), bg=self.bg_sidebar, fg=self.text_sub).pack(pady=5)

        def xac_nhan():
            conn = self.db_connect()
            if conn:
                try:
                    cur = conn.cursor()
                    cur.execute(
                        "SELECT * FROM DAT_TRUOC WHERE MaDinhDanh=%s AND MaSoSach=%s AND TrangThai IN ('Đang chờ', 'Đang giữ sách')",
                        (self.ma_docgia, ma_sach))
                    if cur.fetchone():
                        messagebox.showerror("Lỗi", "Bạn đã nằm trong danh sách chờ của cuốn sách này rồi!")
                        top.destroy()
                        return
                    cur.execute("INSERT INTO DAT_TRUOC (MaDinhDanh, MaSoSach, TrangThai) VALUES (%s, %s, 'Đang chờ')",
                                (self.ma_docgia, ma_sach))
                    conn.commit()
                    messagebox.showinfo("Thành công",
                                        "Gửi yêu cầu đặt trước thành công!\nHệ thống sẽ thông báo ngay khi có sách trả về.")
                    top.destroy()
                except Exception as e:
                    messagebox.showerror("Lỗi", str(e))
                finally:
                    conn.close()

        def huy_bo():
            top.destroy()

        f_btn = Frame(top, bg=self.bg_sidebar)
        f_btn.pack(pady=20)
        Button(f_btn, text="Xác nhận đặt trước", command=xac_nhan, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, padx=15, pady=8, cursor="hand2").pack(side=LEFT, padx=10)
        Button(f_btn, text="Hủy bỏ", command=huy_bo, bg="#9CA3AF", fg="white", font=("Segoe UI", 10, "bold"), bd=0,
               padx=15, pady=8, cursor="hand2").pack(side=LEFT, padx=10)

    # =====================================================
    # UC-06, UC-07 & TÍCH HỢP QUẢN LÝ ĐẶT TRƯỚC
    # =====================================================
    def tab_theodoi(self):
        self.clear_main()
        Label(self.main_content, text="📖 THEO DÕI MƯỢN SÁCH & ĐẶT TRƯỚC", font=("Segoe UI", 20, "bold"), bg=self.bg_app,
              fg=self.text_main).pack(pady=20, anchor=W, padx=30)

        nb = ttk.Notebook(self.main_content)
        nb.pack(fill=BOTH, expand=True, padx=30, pady=10)

        # --- THẺ 1: SÁCH ĐANG MƯỢN ---
        t_muon = Frame(nb, bg=self.bg_sidebar)
        nb.add(t_muon, text="Sách Đang Mượn & Gia Hạn")

        self.tv_muon = ttk.Treeview(t_muon, columns=("maphieu", "tensach", "ngaymuon", "hantra", "canhbao"),
                                    show="headings", height=10)
        for c, h in [("maphieu", "Mã Phiếu"), ("tensach", "Tên Sách"), ("ngaymuon", "Ngày Mượn"), ("hantra", "Hạn Trả"),
                     ("canhbao", "Tình Trạng")]:
            self.tv_muon.heading(c, text=h)
        self.tv_muon.pack(fill=BOTH, expand=True, padx=10, pady=10)
        Button(t_muon, text="🔁 GỬI YÊU CẦU GIA HẠN", command=self.gia_han, font=("Segoe UI", 11, "bold"),
               bg=self.color_primary, fg="white", bd=0, padx=20, pady=10, cursor="hand2").pack(pady=10)

        # --- THẺ 2: SÁCH ĐÃ ĐẶT TRƯỚC (CHỜ LẤY) ---
        t_dt = Frame(nb, bg=self.bg_sidebar)
        nb.add(t_dt, text="Sách Đã Đặt Trước (Chờ lấy)")

        self.tv_dattruoc = ttk.Treeview(t_dt, columns=("madt", "masach", "tensach", "ngaydat", "tt"), show="headings",
                                        height=10)
        for c, h in [("madt", "Mã ĐT"), ("masach", "Mã Sách"), ("tensach", "Tên Sách"), ("ngaydat", "Ngày Đặt"),
                     ("tt", "Trạng Thái")]:
            self.tv_dattruoc.heading(c, text=h)
        self.tv_dattruoc.pack(fill=BOTH, expand=True, padx=10, pady=10)
        Button(t_dt, text="❌ Hủy Đặt Trước", command=self.huy_dat_truoc, font=("Segoe UI", 11, "bold"),
               bg=self.color_danger, fg="white", bd=0, padx=20, pady=10, cursor="hand2").pack(pady=10)

        # LOAD DATA
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            # 1. Load Mượn
            cur.execute(
                "SELECT pm.MaPhieuMuon, s.TenSach, pm.NgayMuonThucTe, pm.HanTra FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s AND pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL",
                (self.ma_docgia,))
            for r in cur.fetchall():
                canh_bao = "Chưa xác định"
                if r[3]:
                    delta = (r[3] - datetime.now()).days
                    canh_bao = f"❌ Đã quá hạn {abs(delta)} ngày" if delta < 0 else f"✅ Còn {delta} ngày"
                ten_sach = f"📗 {r[1]}"
                self.tv_muon.insert("", END, values=(r[0], ten_sach, r[2], r[3], canh_bao))

            # 2. Load Đặt trước
            cur.execute(
                "SELECT dt.MaDatTruoc, dt.MaSoSach, s.TenSach, dt.NgayDat, dt.TrangThai FROM DAT_TRUOC dt JOIN SACH s ON dt.MaSoSach=s.MaSoSach WHERE dt.MaDinhDanh=%s AND dt.TrangThai IN ('Đang chờ', 'Đang giữ sách')",
                (self.ma_docgia,))
            for r in cur.fetchall():
                icon_tt = "⏳ Đang chờ" if r[4] == "Đang chờ" else "🔔 Đang giữ sách tại quầy"
                ten_sach = f"📙 {r[2]}"
                self.tv_dattruoc.insert("", END, values=(r[0], r[1], ten_sach, r[3], icon_tt))
            conn.close()

    def gia_han(self):
        sel = self.tv_muon.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Chọn phiếu mượn cần gia hạn!")
        ma_phieu = self.tv_muon.item(sel)['values'][0]
        conn = self.db_connect()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("SELECT COUNT(*) FROM GIA_HAN WHERE MaPhieuMuon=%s AND TrangThai='Chờ duyệt'", (ma_phieu,))
                if cur.fetchone()[0] > 0:
                    return messagebox.showerror("Lỗi", "Yêu cầu gia hạn của bạn đang chờ thủ thư phê duyệt rồi!")

                cur.execute("SELECT COUNT(*) FROM GIA_HAN WHERE MaPhieuMuon=%s AND TrangThai='Đã duyệt'", (ma_phieu,))
                if cur.fetchone()[0] >= 2:
                    return messagebox.showerror("Từ chối",
                                                "Sách đã đạt giới hạn số lần gia hạn tối đa (2 lần), vui lòng mang sách đến trả trực tiếp tại quầy!")

                cur.execute("INSERT INTO GIA_HAN (MaPhieuMuon, SoNgayXin, TrangThai) VALUES (%s, 7, 'Chờ duyệt')",
                            (ma_phieu,))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã gửi đơn xin gia hạn. Vui lòng chờ thủ thư phê duyệt.")
            except Exception as e:
                messagebox.showerror("Lỗi", str(e))
            finally:
                conn.close()

    def huy_dat_truoc(self):
        sel = self.tv_dattruoc.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Vui lòng chọn yêu cầu đặt trước cần hủy!")
        ma_dt = self.tv_dattruoc.item(sel)['values'][0]

        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn hủy bỏ yêu cầu xếp hàng chờ cuốn sách này không?"):
            conn = self.db_connect()
            if conn:
                try:
                    cur = conn.cursor()
                    cur.execute("UPDATE DAT_TRUOC SET TrangThai='Đã hủy' WHERE MaDatTruoc=%s", (ma_dt,))
                    conn.commit()
                    messagebox.showinfo("Thành công", "Đã hủy bỏ yêu cầu đặt trước.")
                    self.tab_theodoi()  # Refresh UI
                except Exception as e:
                    messagebox.showerror("Lỗi", str(e))
                finally:
                    conn.close()

    # =====================================================
    # UC-08 & UC-09: LỊCH SỬ GIAO DỊCH (Có Bộ lọc & Icon)
    # =====================================================
    def tab_lichsu(self):
        self.clear_main()
        Label(self.main_content, text="📜 LỊCH SỬ GIAO DỊCH", font=("Segoe UI", 20, "bold"), bg=self.bg_app,
              fg=self.text_main).pack(pady=20, anchor=W, padx=30)

        nb = ttk.Notebook(self.main_content)
        nb.pack(fill=BOTH, expand=True, padx=30, pady=10)

        # TAB LỊCH SỬ MƯỢN
        t_muon = Frame(nb, bg=self.bg_sidebar)
        nb.add(t_muon, text="Lịch sử mượn sách")

        f_loc = Frame(t_muon, bg=self.bg_sidebar)
        f_loc.pack(fill=X, padx=10, pady=10)
        Label(f_loc, text="Bộ lọc trạng thái:", bg=self.bg_sidebar).pack(side=LEFT, padx=(0, 10))
        self.cb_loc_ls = ttk.Combobox(f_loc, values=["Tất cả", "Đã trả", "Chưa trả", "Quá hạn"], state="readonly",
                                      width=15, font=("Segoe UI", 10))
        self.cb_loc_ls.current(0)
        self.cb_loc_ls.pack(side=LEFT)
        self.cb_loc_ls.bind("<<ComboboxSelected>>", self.load_ls_muon)

        self.tv_lsmuon = ttk.Treeview(t_muon, columns=("maphieu", "tensach", "ngaymuon", "hantra", "trangthai"),
                                      show="headings", height=10)
        for c, h in [("maphieu", "Mã Phiếu"), ("tensach", "Tên Sách"), ("ngaymuon", "Ngày Mượn"), ("hantra", "Hạn Trả"),
                     ("trangthai", "Trạng thái")]: self.tv_lsmuon.heading(c, text=h)
        self.tv_lsmuon.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # TAB LỊCH SỬ TRẢ
        t_tra = Frame(nb, bg=self.bg_sidebar)
        nb.add(t_tra, text="Lịch sử trả sách")
        self.tv_lstra = ttk.Treeview(t_tra, columns=("maphieu", "tensach", "ngaytra", "tinhtrang"), show="headings",
                                     height=10)
        for c, h in [("maphieu", "Mã Phiếu"), ("tensach", "Tên Sách"), ("ngaytra", "Ngày Trả thực tế"),
                     ("tinhtrang", "Tình trạng sách (Ghi chú)")]: self.tv_lstra.heading(c, text=h)
        self.tv_lstra.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.load_ls_muon()
        self.load_ls_tra()

    def load_ls_muon(self, event=None):
        self.tv_lsmuon.delete(*self.tv_lsmuon.get_children())
        loc = self.cb_loc_ls.get()
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            if loc == "Đã trả":
                query = "SELECT pm.MaPhieuMuon, s.TenSach, pm.NgayMuonThucTe, pm.HanTra, 'Đã trả' FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s AND ct.NgayTraThucTe IS NOT NULL"
            elif loc == "Chưa trả":
                query = "SELECT pm.MaPhieuMuon, s.TenSach, pm.NgayMuonThucTe, pm.HanTra, 'Chưa trả' FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s AND pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL AND pm.HanTra >= NOW()"
            elif loc == "Quá hạn":
                query = "SELECT pm.MaPhieuMuon, s.TenSach, pm.NgayMuonThucTe, pm.HanTra, 'Quá hạn' FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s AND pm.TrangThai='Đang mượn' AND ct.NgayTraThucTe IS NULL AND pm.HanTra < NOW()"
            else:
                query = "SELECT pm.MaPhieuMuon, s.TenSach, pm.NgayMuonThucTe, pm.HanTra, IF(ct.NgayTraThucTe IS NOT NULL, 'Đã trả', IF(pm.HanTra < NOW(), 'Quá hạn', 'Chưa trả')) FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s"

            cur.execute(query, (self.ma_docgia,))
            for r in cur.fetchall():
                ten_sach = f"📙 {r[1]}"
                trang_thai = r[4]
                if trang_thai == "Đã trả":
                    icon_tt = "✅ Đã trả"
                elif trang_thai == "Chưa trả":
                    icon_tt = "⏳ Chưa trả"
                elif trang_thai == "Quá hạn":
                    icon_tt = "❌ Quá hạn"
                else:
                    icon_tt = trang_thai

                self.tv_lsmuon.insert("", END, values=(r[0], ten_sach, r[2], r[3], icon_tt))
            conn.close()

    def load_ls_tra(self):
        self.tv_lstra.delete(*self.tv_lstra.get_children())
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT pm.MaPhieuMuon, s.TenSach, ct.NgayTraThucTe, ct.TinhTrangTra FROM PHIEU_MUON pm JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon JOIN SACH s ON ct.MaSoSach = s.MaSoSach WHERE pm.MaDinhDanh=%s AND ct.NgayTraThucTe IS NOT NULL",
                (self.ma_docgia,))
            for r in cur.fetchall():
                ten_sach = f"📓 {r[1]}"
                self.tv_lstra.insert("", END, values=(r[0], ten_sach, r[2], r[3]))
            conn.close()

    # =====================================================
    # UC-10: THANH TOÁN TIỀN PHẠT (Tích hợp Cổng thanh toán ảo)
    # =====================================================
    def tab_phiphat(self):
        self.clear_main()
        Label(self.main_content, text="💰 QUẢN LÝ PHÍ PHẠT", font=("Segoe UI", 20, "bold"), bg=self.bg_app,
              fg=self.color_danger).pack(pady=20, anchor=W, padx=30)
        self.tv_phat = ttk.Treeview(self.main_content, columns=("maphat", "sotien", "lydo", "trangthai"),
                                    show="headings", height=10)
        for c, h in [("maphat", "Mã Phạt"), ("sotien", "Số Tiền (VNĐ)"), ("lydo", "Lý Do Phạt"),
                     ("trangthai", "Trạng Thái")]: self.tv_phat.heading(c, text=h)
        self.tv_phat.pack(fill=BOTH, expand=True, padx=30, pady=10)
        Button(self.main_content, text="THANH TOÁN TRỰC TUYẾN", command=self.thanh_toan_popup,
               font=("Segoe UI", 11, "bold"), bg=self.color_primary, fg="white", bd=0, padx=20, pady=10,
               cursor="hand2").pack(pady=10)

        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT MaPhieuPhat, SoTien, LyDo, TrangThai FROM PHIEU_PHAT WHERE MaDinhDanh=%s",
                        (self.ma_docgia,))
            for r in cur.fetchall(): self.tv_phat.insert("", END, values=r)
            conn.close()

    def thanh_toan_popup(self):
        sel = self.tv_phat.focus()
        if not sel: return messagebox.showwarning("Lỗi", "Chọn khoản phạt cần thanh toán!")
        ma_phat, sotien, tt = self.tv_phat.item(sel)['values'][0], self.tv_phat.item(sel)['values'][1], \
            self.tv_phat.item(sel)['values'][3]
        if tt == "Đã thanh toán": return messagebox.showinfo("Thông báo", "Khoản này đã được thanh toán!")

        top = Toplevel(self.root)
        top.title("Cổng thanh toán trực tuyến")
        top.geometry("400x300")
        top.config(bg=self.bg_sidebar)
        top.grab_set()

        Label(top, text="CHỌN PHƯƠNG THỨC THANH TOÁN", font=("Segoe UI", 12, "bold"), bg=self.bg_sidebar,
              fg=self.text_main).pack(pady=20)
        Label(top, text=f"Số tiền cần thanh toán: {sotien} VNĐ", font=("Segoe UI", 11), bg=self.bg_sidebar,
              fg=self.color_danger).pack(pady=5)

        def xu_ly_thanh_toan(phuong_thuc):
            top.destroy()
            messagebox.showinfo("Giao dịch IPN", f"Đang kết nối cổng {phuong_thuc}...\nThanh toán thành công!")
            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("UPDATE PHIEU_PHAT SET TrangThai='Đã thanh toán' WHERE MaPhieuPhat=%s", (ma_phat,))
                cur.execute("UPDATE DOC_GIA SET TrangThai='Hoạt động' WHERE MaDinhDanh=%s", (self.ma_docgia,))
                conn.commit();
                conn.close()
                self.tab_phiphat()
                messagebox.showinfo("Hoàn tất", "Giao dịch thành công. Đã mở khóa tài khoản thư viện của bạn!")

        Button(top, text="Quét mã QR Ngân Hàng", command=lambda: xu_ly_thanh_toan("QR Bank"), bg="#27AE60", fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, pady=8).pack(fill=X, padx=40, pady=5)
        Button(top, text="Thanh toán qua MoMo", command=lambda: xu_ly_thanh_toan("MoMo"), bg="#A50064", fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, pady=8).pack(fill=X, padx=40, pady=5)
        Button(top, text="Thanh toán qua VNPay", command=lambda: xu_ly_thanh_toan("VNPay"), bg="#005BAA", fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, pady=8).pack(fill=X, padx=40, pady=5)

    # =====================================================
    # UC-11: QUẢN LÝ TÀI KHOẢN CÁ NHÂN
    # =====================================================
    def tab_canhan(self):
        self.clear_main()
        Label(self.main_content, text="👤 THÔNG TIN CÁ NHÂN", font=("Segoe UI", 20, "bold"), bg=self.bg_app,
              fg=self.text_main).pack(pady=20, anchor=W, padx=30)
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT MaDinhDanh, Ho, Ten, Email, SDT, TrangThai FROM DOC_GIA WHERE MaDinhDanh=%s",
                        (self.ma_docgia,))
            row = cur.fetchone();
            conn.close()
            if row:
                card = Frame(self.main_content, bg=self.bg_sidebar, highlightbackground="#E5E7EB", highlightthickness=1,
                             padx=40, pady=30)
                card.pack(pady=10)
                self.entries = {}
                labels = ["MSSV:", "Họ:", "Tên:", "Email:", "SĐT:", "Trạng thái tài khoản:"]
                for i, text in enumerate(labels):
                    Label(card, text=text, font=("Segoe UI", 11, "bold"), bg=self.bg_sidebar, fg=self.text_main).grid(
                        row=i, column=0, padx=20, pady=10, sticky="w")
                    ent = Entry(card, font=("Segoe UI", 11), width=30, bg=self.bg_app, bd=0);
                    ent.grid(row=i, column=1, pady=10, ipady=8)
                    ent.insert(0, str(row[i]))
                    if i in [0, 1, 2, 5]: ent.config(state="readonly")
                    self.entries[text] = ent

                f_btn = Frame(self.main_content, bg=self.bg_app);
                f_btn.pack(pady=10)
                Button(f_btn, text="Cập nhật Email/SĐT", command=self.cap_nhat_tt, bg=self.color_primary, fg="white",
                       font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT, padx=10)
                Button(f_btn, text="Đổi mật khẩu", command=self.popup_doi_mk, bg="#4B5563", fg="white",
                       font=("Segoe UI", 11, "bold"), bd=0, padx=20, pady=10).pack(side=LEFT, padx=10)

    def cap_nhat_tt(self):
        email, sdt = self.entries["Email:"].get().strip(), self.entries["SĐT:"].get().strip()
        conn = self.db_connect()
        if conn:
            cur = conn.cursor()
            cur.execute("UPDATE DOC_GIA SET Email=%s, SDT=%s WHERE MaDinhDanh=%s", (email, sdt, self.ma_docgia))
            conn.commit();
            conn.close()
            messagebox.showinfo("Thành công", "Đã cập nhật hồ sơ cá nhân!")

    def popup_doi_mk(self):
        top = Toplevel(self.root)
        top.title("Đổi Mật Khẩu")
        top.geometry("350x250")
        top.config(bg=self.bg_sidebar)
        top.grab_set()

        Label(top, text="Mật khẩu cũ:", bg=self.bg_sidebar, font=("Segoe UI", 9, "bold")).pack(anchor=W, padx=30,
                                                                                               pady=(20, 2))
        e_old = Entry(top, show="•", font=("Segoe UI", 11), bg=self.bg_app, bd=0);
        e_old.pack(fill=X, padx=30, ipady=5)

        Label(top, text="Mật khẩu mới:", bg=self.bg_sidebar, font=("Segoe UI", 9, "bold")).pack(anchor=W, padx=30,
                                                                                                pady=(10, 2))
        e_new = Entry(top, show="•", font=("Segoe UI", 11), bg=self.bg_app, bd=0);
        e_new.pack(fill=X, padx=30, ipady=5)

        def xac_nhan():
            old_pass = e_old.get().strip()
            new_pass = e_new.get().strip()
            if not old_pass or not new_pass: return messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ!")

            conn = self.db_connect()
            if conn:
                cur = conn.cursor()
                cur.execute("SELECT MatKhau FROM DOC_GIA WHERE MaDinhDanh=%s", (self.ma_docgia,))
                if cur.fetchone()[0] != old_pass:
                    conn.close();
                    return messagebox.showerror("Lỗi", "Mật khẩu cũ không chính xác!")

                cur.execute("UPDATE DOC_GIA SET MatKhau=%s WHERE MaDinhDanh=%s", (new_pass, self.ma_docgia))
                conn.commit();
                conn.close()
                top.destroy()
                messagebox.showinfo("Thành công", "Đổi mật khẩu thành công!")

        Button(top, text="Xác nhận đổi", command=xac_nhan, bg=self.color_success, fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, pady=8).pack(fill=X, padx=30, pady=20)


if __name__ == "__main__":
    root = Tk()
    ma = sys.argv[1] if len(sys.argv) > 1 else "sv01"
    app = AppDocGia(root, ma)
    root.mainloop()