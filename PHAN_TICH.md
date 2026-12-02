# PHÂN TÍCH VÀ THIẾT KẾ – VIETJET CHECK-IN CLI

## 1. Cấu trúc dữ liệu

Sử dụng list hai chiều `passengers`. Mỗi hành khách có cấu trúc `[code, full_name, luggage]`, trong đó mã và họ tên là chuỗi, hành lý là số nguyên kg.

Danh sách luôn tăng dần theo mã đặt chỗ; không có hai hành khách trùng mã. `make_passengers()` tạo bản sao cả list ngoài và các list con, tránh sửa dữ liệu mẫu gốc.

## 2. Input / Output

| Chức năng | Input | Output bình thường | Trường hợp lỗi / biên |
| --- | --- | --- | --- |
| Xem toàn bộ | Menu chính 1, menu phụ 1 | Danh sách và `Tổng: <n> hành khách` | Danh sách rỗng: tổng 0 |
| Xem k người đầu | Menu phụ 2, k | Tối đa k người đầu | k không nguyên dương: `Lỗi: Số hành khách phải là số nguyên dương`; k > n: in tất cả |
| Xem k người cuối | Menu phụ 3, k | Tối đa k người cuối, giữ số thứ tự trong danh sách | Tương tự k người đầu |
| Check-in | Mã, họ tên, hành lý | `Đã check-in <mã> ở vị trí <i>/<n>.` (i tính từ 1, n sau khi thêm) | Mã sai, trùng mã, tên trống, kg không nguyên hoặc ngoài 0–40: báo lỗi, giữ nguyên danh sách |
| Tìm tuần tự | Menu chính 3, menu phụ 1, mã | Thông tin khách hoặc `không có <mã>`, số mã đã xét | Mã sai: báo lỗi; không thấy: xét n mã |
| Tìm có dừng sớm | Menu phụ 2, mã | Thông tin khách hoặc `không có <mã>`, số mã đã xét | Mã sai: báo lỗi; dừng khi mã hiện tại lớn hơn mã tìm |
| Thống kê | Menu chính 4 | Tổng kg và số khách có hành lý > 20 kg | Danh sách rỗng: (0, 0); đúng 20 kg không tính vượt |
| Thoát | Menu chính 5 | `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` | Kết thúc vòng lặp |

### Thông báo lỗi

- Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
- Mã trùng: `Lỗi: Mã đặt chỗ đã check-in`.
- Tên trống: `Lỗi: Họ tên không được để trống`.
- Hành lý sai: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40`.
- k sai: `Lỗi: Số hành khách phải là số nguyên dương`.
- Menu phụ sai: `Lựa chọn không hợp lệ.`
- Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

Mã được loại khoảng trắng hai đầu, chuyển sang chữ hoa và kiểm tra bằng mẫu `[A-Z]{2}[0-9]{3}`. Họ tên được loại khoảng trắng hai đầu; 0 và 40 kg đều hợp lệ. Vị trí chèn nhỏ nhất là 1, lớn nhất là n + 1 với n trước khi thêm.

## 3. Luồng chương trình

```text
Bắt đầu
    passengers = make_passengers()
    Lặp:
        In menu chính
        Nhập lựa chọn
        1 -> Xem danh sách theo menu phụ
        2 -> Nhập mã, họ tên, kg; kiểm tra và chèn đúng vị trí
        3 -> Chọn thuật toán tìm; nhập mã và in kết quả
        4 -> Duyệt danh sách, tính tổng kg và số khách vượt 20 kg
        5 -> In lời chào, thoát vòng lặp
        Khác -> In lỗi menu chính
        Nếu ValueError -> In thông báo lỗi rồi trở lại menu chính
Kết thúc
```

Hàm nghiệp vụ không gọi input hoặc print. Hàm giao diện nhận input, gọi nghiệp vụ và trình bày kết quả. Dữ liệu sai dùng ValueError, được xử lý tại vòng lặp chính.

## 4. Hai thuật toán tìm kiếm

### 4.1. Tìm tuần tự

```text
comparisons = 0
Cho mỗi passenger trong passengers:
    comparisons += 1
    Nếu passenger.code == code:
        Trả về passenger, comparisons
Trả về None, comparisons
```

### 4.2. Tìm có dừng sớm

```text
comparisons = 0
Cho mỗi passenger trong passengers:
    comparisons += 1
    Nếu passenger.code == code:
        Trả về passenger, comparisons
    Nếu passenger.code > code:
        Dừng vòng lặp
Trả về None, comparisons
```

Danh sách tăng dần nên khi gặp mã lớn hơn mã cần tìm, các phần tử phía sau cũng lớn hơn mã cần tìm. Không cần duyệt tiếp.

Quy ước theo màn hình mẫu: mỗi mã hành khách được xét tính một lần so sánh, không đếm riêng từng phép toán == và > trong Python.

### 4.3. Bảng số lần so sánh

Danh sách ban đầu: AB123, BK207, CK310, DN452, HV518, QT609.

| Mã tìm | Kết quả | Tuần tự | Dừng sớm | Tiết kiệm | Tỷ lệ giảm |
| --- | --- | ---: | ---: | ---: | ---: |
| DN452 | Có ở vị trí 4 | 4 | 4 | 0 | 0% |
| CA000 | Không có; dừng tại CK310 | 6 | 3 | 3 | 50% |
| AA000 | Không có; dừng tại AB123 | 6 | 1 | 5 | 83,33% |
| ZZ999 | Không có; lớn hơn mọi mã | 6 | 6 | 0 | 0% |

Dừng sớm có lợi khi mã không tồn tại và gặp một mã lớn hơn trước cuối danh sách. Không giảm số mã xét khi mã tồn tại hoặc mã không tồn tại nhưng điểm dừng nằm ở cuối danh sách hay sau cuối danh sách. Nếu không sắp xếp trước, không được dùng điều kiện dừng sớm.

| Thuật toán | Tốt nhất | Xấu nhất | Bộ nhớ phụ |
| --- | --- | --- | --- |
| Tìm tuần tự | O(1) | O(n) | O(1) |
| Tìm có dừng sớm | O(1) | O(n) | O(1) |

Cả hai có Big-O xấu nhất O(n) vì có thể phải xét đủ n mã. Dừng sớm chỉ cải thiện số bước ở một số đầu vào, không thay đổi độ phức tạp xấu nhất.

## 5. Check-in giữ thứ tự

Tìm vị trí đầu tiên có mã lớn hơn hoặc bằng mã mới bằng vòng lặp. Nếu bằng, báo trùng. Kiểm tra họ tên và hành lý trước khi thay đổi danh sách. Sau đó dùng `list.insert(index, passenger)`.

Với n khách trước khi thêm, index i tính từ 0:

- Tìm vị trí: xét i + 1 mã nếu i < n, hoặc n mã nếu chèn cuối. Chi phí O(n) trong trường hợp xấu nhất.
- Chèn: dịch chuyển n - i phần tử nếu không tính việc cấp phát lại vùng nhớ. Trường hợp xấu nhất O(n), chèn cuối có chi phí khấu hao O(1).
- Chèn đầu: tìm sau khi xét 1 mã, dịch n phần tử.
- Chèn cuối: xét n mã, không dịch phần tử (có thể phải cấp phát lại bộ nhớ).
- Tổng thời gian: O(n) + O(n) = O(n), không phải O(n²) vì hai thao tác thực hiện nối tiếp.

## 6. Thống kê hành lý

```text
total_kg = 0
overweight_count = 0
Cho mỗi passenger:
    total_kg += passenger.luggage
    Nếu passenger.luggage > 20:
        overweight_count += 1
Trả về total_kg, overweight_count
```

Thời gian O(n) vì duyệt đúng một lượt. Bộ nhớ phụ O(1) theo mô hình phân tích thông thường vì chỉ dùng hai biến tích lũy và một số biến tạm cố định; không tạo list phụ, không phụ thuộc số hành khách.

## 7. Độ phức tạp các chức năng còn lại

| Chức năng | Thời gian | Bộ nhớ phụ |
| --- | --- | --- |
| Xem toàn bộ | O(n) | O(1) |
| Xem k người đầu/cuối bằng slicing | O(min(k,n)) | O(min(k,n)) |
| Khởi tạo bản sao danh sách | O(n) | O(n) |

## 8. Lưu ý về dữ liệu và kiểm thử

Đề không cung cấp file khung `check_in.py` và `kiem_tra.py`. Bốn bản ghi đầu khớp ví dụ; họ tên và kg của HV518, QT609 là dữ liệu giả định (25 và 18 kg). Tên hàm, chữ ký hàm, giá trị trả về và ba thông báo lỗi check-in không được trích nguyên văn trong đề được chọn cho phiên bản độc lập này. Cần đối chiếu với file khung khi có để tương thích bộ chấm chính thức.
