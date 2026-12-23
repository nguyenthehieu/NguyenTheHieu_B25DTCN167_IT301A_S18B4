## 1. Phân tích Input / Output

### Chức năng 1: Xem thứ tự lên máy bay

- Input: Không có.
- Output: Danh sách hành khách được sắp xếp theo thứ tự ưu tiên.
- Nhóm Hỗ trợ đặc biệt lên trước.
- Tiếp theo là SkyBoss.
- Cuối cùng là Thường.
- Trong cùng nhóm, hàng ghế lớn lên trước.
- Nếu cùng hàng thì chữ ghế A đến F.
- Nếu không còn khách thì in "Không còn khách chờ".
- Không làm thay đổi danh sách check-in gốc.

### Chức năng 2: Check-in hành khách

- Input:
  - Mã vé.
  - Nhóm hành khách.
  - Ghế ngồi.
- Output:
  - Check-in thành công: "Đã check-in <mã>".
  - Mã vé sai định dạng: Báo lỗi mã vé.
  - Mã vé đã tồn tại: Báo lỗi hành khách đã check-in.
  - Nhóm không hợp lệ: Báo lỗi nhóm.
  - Ghế sai định dạng: Báo lỗi ghế.
  - Ghế đã có người: Báo lỗi ghế đã có người.
- Mã vé, nhóm và ghế được chuẩn hóa trước khi lưu.

### Chức năng 3: Mời k khách lên máy bay

- Input: Số khách k.
- Output:
  - Lấy k khách đầu tiên theo thứ tự ưu tiên.
  - In danh sách mã vé được mời.
  - Xóa các khách đã mời khỏi danh sách chờ.
  - Nếu k nhỏ hơn 1 hoặc lớn hơn số khách chờ thì báo lỗi.
  - Nếu nhập chữ thì báo lỗi số khách.

### Chức năng 4: Thoát

- Input: Lựa chọn 4.
- Output: In số khách còn chờ và kết thúc chương trình.

---

## 2. Kiểm tra dữ liệu đầu vào

### Mã vé

Mã vé phải có dạng VJ và 4 chữ số.

Ví dụ:

- vj1007 -> VJ1007: Hợp lệ.
- VJ1001: Hợp lệ.
- AB1234: Không hợp lệ.
- VJ123: Không hợp lệ.
- VJ12AB: Không hợp lệ.

### Nhóm hành khách

Có 3 nhóm hợp lệ:

- Hỗ trợ đặc biệt.
- SkyBoss.
- Thường.

Không phân biệt chữ hoa và chữ thường.

Ví dụ:

- thường -> Thường.
- skyboss -> SkyBoss.
- hỗ trợ đặc biệt -> Hỗ trợ đặc biệt.
- VIP -> Không hợp lệ.

### Ghế ngồi

Ghế gồm hàng từ 1 đến 40 và chữ từ A đến F.

Ví dụ:

- 31F: Hợp lệ.
- 25d -> 25D: Hợp lệ.
- 1A: Hợp lệ.
- 40F: Hợp lệ.
- 0A: Không hợp lệ.
- 41A: Không hợp lệ.
- 31G: Không hợp lệ.

---

## 3. Thiết kế khóa so sánh

Bài toán có 3 tiêu chí sắp xếp:

1. Nhóm hành khách: Hỗ trợ đặc biệt, SkyBoss, Thường.
2. Hàng ghế: Số hàng lớn hơn đứng trước.
3. Chữ ghế: A đến F.

Ta sử dụng một tuple làm khóa so sánh.

### Quy đổi nhóm thành số ưu tiên

- Hỗ trợ đặc biệt = 0.
- SkyBoss = 1.
- Thường = 2.

### Quy đổi hàng ghế

Vì hàng ghế lớn phải đứng trước nên sử dụng số âm:

```python
-hang
```

Ví dụ:

- Hàng 31 -> -31.
- Hàng 18 -> -18.
- Hàng 2 -> -2.

Khi so sánh tăng dần, -31 sẽ đứng trước -18 và -2.

### Khóa so sánh hoàn chỉnh

```python
(uu_tien, -hang, chu_ghe)
```

Ví dụ:

```text
Hỗ trợ đặc biệt, 18B -> (0, -18, B)
SkyBoss, 2A          -> (1, -2, A)
Thường, 31A          -> (2, -31, A)
Thường, 31F          -> (2, -31, F)
Thường, 12C          -> (2, -12, C)
```

Nhờ vậy chỉ cần so sánh tuple theo thứ tự tăng dần là giải quyết được cả 3 tiêu chí.

---

## 4. Giải thuật Insertion sort

### Ý tưởng

Insertion sort là thuật toán sắp xếp chèn.

Thuật toán chia danh sách thành hai phần:

- Phần bên trái đã được sắp xếp.
- Phần bên phải chưa được sắp xếp.

Mỗi lượt lấy một khách ở phần chưa sắp xếp, tìm vị trí phù hợp trong phần đã sắp xếp rồi chèn vào.

Trong bài này sử dụng khóa:

```python
(uu_tien, -hang, chu_ghe)
```

### Các bước thực hiện

- B1: Sao chép từng khách sang danh sách mới.
- B2: Bắt đầu từ khách thứ hai.
- B3: Lưu khách hiện tại vào biến key.
- B4: So sánh key với khách đứng trước.
- B5: Nếu khóa của khách trước lớn hơn khóa key thì dịch khách trước sang phải.
- B6: Tiếp tục so sánh các khách phía trước.
- B7: Chèn key vào vị trí phù hợp.
- B8: Lặp lại đến hết danh sách.
- B9: Trả về danh sách đã sắp xếp.

### Mã giả

```text
SAO CHEP danh sach hanh khach

FOR i tu 1 den n - 1:

    key = danh_sach[i]
    j = i - 1

    WHILE j >= 0:

        IF khoa(danh_sach[j]) > khoa(key):
            dich danh_sach[j] sang phai
            j = j - 1

        ELSE:
            BREAK

    Chen key vao vi tri j + 1

RETURN danh sach
```

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[i = 1]
    C --> D{i < n?}
    D -- Không --> K[Trả về danh sách]
    K --> L([Kết thúc])
    D -- Có --> E[Lưu key và j = i - 1]
    E --> F{j >= 0?}
    F -- Không --> I[Chèn key tại j + 1]
    F -- Có --> G{Khóa khách trước lớn hơn key?}
    G -- Có --> H[Dịch khách sang phải, giảm j]
    H --> F
    G -- Không --> I
    I --> J[Tăng i]
    J --> D
```

---

## 5. Chạy tay Insertion sort với 6 khách mẫu

### Danh sách ban đầu

```text
[
    ["VJ1001", "Thường", "12C"],
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1006", "SkyBoss", "1C"]
]
```

### Lượt 1

- Lấy VJ1002 làm key.
- SkyBoss có ưu tiên cao hơn Thường.
- Dịch VJ1001 sang phải.

```text
[
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1001", "Thường", "12C"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1006", "SkyBoss", "1C"]
]
```

### Lượt 2

- Lấy VJ1003 làm key.
- VJ1003 thuộc nhóm Thường.
- Nhóm Thường có ưu tiên thấp hơn SkyBoss nên giữ nguyên vị trí.

```text
[
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1001", "Thường", "12C"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1006", "SkyBoss", "1C"]
]
```

### Lượt 3

- Lấy VJ1004 làm key.
- Hỗ trợ đặc biệt có ưu tiên cao nhất.
- Dịch các khách phía trước sang phải.
- Chèn VJ1004 lên đầu.

```text
[
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1001", "Thường", "12C"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1006", "SkyBoss", "1C"]
]
```

### Lượt 4

- Lấy VJ1005 làm key.
- Cùng nhóm Thường với VJ1003 và VJ1001.
- Hàng 31 lớn hơn hàng 12 nên VJ1005 đứng trước VJ1001.
- Chữ A nhỏ hơn F nên VJ1005 đứng trước VJ1003.

```text
[
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1001", "Thường", "12C"],
    ["VJ1006", "SkyBoss", "1C"]
]
```

### Lượt 5

- Lấy VJ1006 làm key.
- Cùng nhóm SkyBoss với VJ1002.
- Hàng 1 nhỏ hơn hàng 2 nên VJ1006 đứng sau VJ1002.
- Chèn VJ1006 vào vị trí thứ 3.

```text
[
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1006", "SkyBoss", "1C"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1001", "Thường", "12C"]
]
```

### Kết quả cuối cùng

```text
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C
```

---

## 6. Phân tích độ phức tạp

Với n hành khách:

### Trường hợp tốt nhất

Danh sách đã được sắp xếp đúng thứ tự.

Mỗi khách chỉ cần so sánh một lần với khách đứng trước.

Số phép so sánh:

```text
n - 1
```

Độ phức tạp: O(n).

### Trường hợp trung bình

Các khách có thứ tự ngẫu nhiên.

Độ phức tạp: O(n²).

### Trường hợp xấu nhất

Danh sách bị sắp xếp ngược hoàn toàn.

Số phép so sánh:

```text
1 + 2 + 3 + ... + (n - 1)

= n * (n - 1) / 2
```

Độ phức tạp: O(n²).

### Độ phức tạp bộ nhớ

O(n) do chương trình tạo danh sách bản sao trước khi sắp xếp.

---

## 7. Vì sao phải sao chép từng khách?

Nếu chỉ sử dụng:

```python
danh_sach = passengers.copy()
```

thì danh sách mới và danh sách gốc vẫn cùng tham chiếu đến các list con.

Nếu thay đổi dữ liệu trong danh sách mới thì dữ liệu trong danh sách gốc cũng có thể bị thay đổi.

Vì vậy cần sao chép từng khách:

```python
danh_sach = []

for khach in passengers:
    danh_sach.append([khach[0], khach[1], khach[2]])
```

Nhờ vậy:

- Danh sách check-in gốc không bị thay đổi khi xem thứ tự.
- Danh sách mới được dùng để sắp xếp.
- Khi mời khách, chương trình tìm và xóa đúng khách khỏi danh sách chờ gốc.

---

## 8. Kết luận

Chương trình sử dụng Insertion sort để sắp xếp hành khách theo thứ tự ưu tiên lên máy bay.

Ba tiêu chí sắp xếp gồm nhóm ưu tiên, hàng ghế giảm dần và chữ ghế tăng dần.

Các chức năng check-in và mời khách đều có kiểm tra dữ liệu đầu vào.

Việc sử dụng bản sao giúp bảo vệ danh sách check-in gốc khi xem thứ tự lên máy bay.
