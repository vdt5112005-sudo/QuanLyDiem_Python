import csv
import math
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent.parent


def doc_du_lieu(duong_dan):
    sinh_vien = []
    with open(duong_dan, encoding="utf-8", newline="") as tep:
        for dong in csv.DictReader(tep):
            try:
                python = float(dong["diem_python"])
                csdl = float(dong["diem_cSDL"])
                if not all(math.isfinite(diem) and 0 <= diem <= 10 for diem in (python, csdl)):
                    raise ValueError
                sinh_vien.append((dong["ma_sv"], dong["ho_ten"], python, csdl))
            except (KeyError, TypeError, ValueError):
                raise ValueError("Dữ liệu sinh viên hoặc điểm không hợp lệ") from None
    return sinh_vien


def tinh_diem_trung_binh(python, csdl):
    return (python + csdl) / 2


def xep_loai(diem):
    if diem >= 8:
        return "Giỏi"
    if diem >= 6.5:
        return "Khá"
    if diem >= 5:
        return "Trung bình"
    return "Yếu"


def main():
    try:
        danh_sach = doc_du_lieu(THU_MUC / "data" / "sinhvien.csv")
    except FileNotFoundError:
        print("Không tìm thấy tệp data/sinhvien.csv")
        return
    except ValueError as loi:
        print(loi)
        return

    if not danh_sach:
        print("Không có dữ liệu sinh viên")
        return

    print("Mã SV | Họ tên | Python | CSDL | Điểm TB | Xếp loại")
    for ma, ten, python, csdl in danh_sach:
        tb = tinh_diem_trung_binh(python, csdl)
        print(f"{ma} | {ten} | {python:.1f} | {csdl:.1f} | {tb:.2f} | {xep_loai(tb)}")

    cao_nhat = max(tinh_diem_trung_binh(sv[2], sv[3]) for sv in danh_sach)
    gioi_nhat = [sv for sv in danh_sach if tinh_diem_trung_binh(sv[2], sv[3]) == cao_nhat]
    bao_cao = [f"Tổng số sinh viên: {len(danh_sach)}", f"Điểm trung bình cao nhất: {cao_nhat:.2f}", "Sinh viên đạt kết quả cao nhất:"]
    bao_cao.extend(f"{sv[0]} - {sv[1]}" for sv in gioi_nhat)
    noi_dung = "\n".join(bao_cao) + "\n"
    print("\n" + noi_dung, end="")
    (THU_MUC / "result").mkdir(exist_ok=True)
    (THU_MUC / "result" / "baocao.txt").write_text(noi_dung, encoding="utf-8")


if __name__ == "__main__":
    main()
