# Quản lý điểm Python

- Họ tên: Vương Đắc Thành
- MSSV: 2400368
- Lớp: Chưa có thông tin

## Đề bài

Xây dựng ứng dụng quản lý điểm học tập bằng Python trên Linux, sử dụng Git và GitHub. Chương trình đọc dữ liệu sinh viên từ CSV, tính điểm trung bình, xếp loại, tìm sinh viên có điểm trung bình cao nhất và lưu báo cáo. Viết kiểm thử, tạo ít nhất hai commit và đưa dự án lên repository công khai `QuanLyDiem_Python`.

## Yêu cầu

- Linux/Ubuntu và Python 3; không cần cài thư viện bổ sung.
- Điểm Python và CSDL nằm trong khoảng từ 0 đến 10.

## Cấu trúc

```text
QuanLyDiem_Python/
├── data/sinhvien.csv
├── src/main.py
├── tests/test_main.py
├── result/baocao.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Chạy chương trình và kiểm thử

Tại thư mục gốc của dự án:

```bash
python3 src/main.py
python3 -m unittest discover -s tests
```

Chương trình hiển thị danh sách và lưu thống kê vào `result/baocao.txt`.

## Dữ liệu và kết quả mẫu

`data/sinhvien.csv` có tiêu đề và mỗi dòng gồm mã sinh viên, họ tên, điểm Python, điểm CSDL:

```csv
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
```

Với dữ liệu mẫu của dự án, báo cáo có 5 sinh viên; điểm trung bình cao nhất là 9.00, thuộc về SV02 - Tran Binh. Xếp loại: Giỏi từ 8; Khá từ 6,5 đến dưới 8; Trung bình từ 5 đến dưới 6,5; Yếu dưới 5.
