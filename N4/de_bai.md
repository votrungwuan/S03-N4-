## N4. Trang đặt lịch của phòng tập nhạc Nốt Trầm

- Mức: Nâng cao (bắt buộc khi được giao)
- Kiến thức: cả ba lesson: biểu mẫu POST, kiểu ô và xác thực, thẻ ngữ nghĩa

**Bối cảnh.** Phòng tập nhạc của nhà văn hóa sinh viên nhận đặt lịch qua tin nhắn: hai ban nhạc trùng ca, nhóm 9 người chen vào phòng 6 chỗ. Ban quản lý cần biểu mẫu đặt lịch và nội quy thành khung riêng.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Hoàn thiện `starter/index.html` gồm hai việc.

**Việc 1.** Trong nội dung chính, thêm biểu mẫu gửi tới `/dat-lich-tap`, không lộ họ tên, số điện thoại trên địa chỉ; ô nào cũng có nhãn:

| Nhãn | Tên trường | Quy tắc |
|---|---|---|
| Họ tên người đặt | `ho_ten` | Bắt buộc |
| Số điện thoại | `so_dien_thoai` | Bắt buộc; 10 chữ số, bắt đầu bằng 0 |
| Ngày tập | `ngay_tap` | Bắt buộc; chọn trên lịch |
| Ca tập | `ca_tap` | Danh sách thả xuống, luôn có sẵn một ca được chọn nên không cần `required`; chọn một trong `ca_sang` (8 giờ đến 10 giờ), `ca_chieu` (14 giờ đến 16 giờ), `ca_toi` (19 giờ đến 21 giờ) |
| Số người | `so_nguoi` | Bắt buộc; từ 1 đến 6; sẵn 1 |
| Cần mượn | `can_muon` | Chọn được cả hai: `dan_phim` (Đàn phím), `bo_trong` (Bộ trống) |

Có nút "Gửi đặt lịch" và "Nhập lại". Nhóm "Cần mượn" được phép bọc trong `fieldset` có `legend` "Cần mượn"; không bắt buộc.

**Việc 2.** Đổi `div class="sidebar"` thành khung nội dung phụ, tiêu đề "Nội quy phòng tập", ba quy định là ba ý ngang hàng.

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`.

**Đầu ra.** Tệp `index.html`. Ví dụ đo trên Chrome:

| Đo | Kết quả |
|---|---|
| Vùng trong cây trợ năng | Từ 4 lên 5 (thêm complementary) |
| Số người 8, bấm gửi | Bị chặn ở ô số người |
| Gửi đủ dữ liệu, đánh dấu cả hai ô mượn | Máy chủ nhận `POST /dat-lich-tap`, thân yêu cầu có `can_muon=dan_phim&can_muon=bo_trong` (thanh địa chỉ không hiện; muốn tự nhìn, tạm đổi `post` thành `get`, gửi một lần, đọc thanh địa chỉ, rồi đổi lại `post`) |

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py`.
