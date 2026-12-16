"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N4")
k.bo_khung(tieu_de="Phòng tập nhạc Nốt Trầm")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.nhom("Phần trang")
k.head_dung_cho()
k.khong_div_thay_vung()
k.mot_main()
k.so_vung("Trang có đủ năm vùng: banner, navigation, main, complementary, contentinfo", dung=5,
          phai_co=("banner", "navigation", "main", "complementary", "contentinfo"))
k.danh_sach("ul", ["Không mang đồ ăn vào phòng.", "Tắt bộ khuếch đại trước khi rút dây.",
                   "Trả phòng đúng giờ cho nhóm sau."], "Nội quy là ba ý ngang hàng")
k.noi_dung("Tắt bộ khuếch đại", "li", "Nội quy nằm trong khung nội dung phụ", trong="aside")
k.dan_y([(1, "Đặt lịch tập"), (2, "Nội quy phòng tập")])
k.lien_ket_trong_trang()
k.nhom("Biểu mẫu đặt lịch")
k.bieu_mau("Biểu mẫu gửi tới /dat-lich-tap bằng post", action="/dat-lich-tap", method="post")
k.it_nhat("form", 1, "Biểu mẫu nằm trong nội dung chính", trong="main")
k.o_trong_bieu_mau()
k.o_nhap("ho_ten", "Họ tên người đặt: bắt buộc", kieu="text", nhan="Họ tên", bat_buoc=True)
k.o_nhap("so_dien_thoai", "Số điện thoại: bắt buộc, 10 chữ số bắt đầu bằng 0", kieu="tel", nhan="Số điện thoại",
         bat_buoc=True, khop_mau=(["0912000345"], ["091200034", "1912000345", "09120003456"]))
k.o_nhap("ngay_tap", "Ngày tập: bắt buộc, chọn trên lịch", kieu="date", nhan="Ngày tập", bat_buoc=True)
k.danh_sach_chon("ca_tap", "Ca tập: chọn một trong ba ca, gửi đúng value",
                 [("ca_sang", "8 giờ đến 10 giờ"), ("ca_chieu", "14 giờ đến 16 giờ"), ("ca_toi", "19 giờ đến 21 giờ")], nhan="Ca tập")
k.o_nhap("so_nguoi", "Số người: bắt buộc, từ 1 đến 6, mở trang đã sẵn 1", kieu="number", nhan="Số người",
         bat_buoc=True, min="1", max="6", gia_tri="1")
k.nhom_chon("can_muon", "Cần mượn: chọn được cả hai, cùng tên trường can_muon", kieu="checkbox",
            cac_gia_tri=["dan_phim", "bo_trong"], cac_nhan=["Đàn phím", "Bộ trống"])
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Gửi đặt lịch", "Nút \"Gửi đặt lịch\" gửi biểu mẫu")
k.nut("reset", "Nhập lại", "Nút \"Nhập lại\" đưa các ô về ban đầu, không gửi")
k.ket_luan()
