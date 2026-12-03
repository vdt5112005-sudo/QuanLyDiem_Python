import tempfile
import unittest
from pathlib import Path

from src.main import doc_du_lieu, tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8, 7.5), 7.75)

    def test_xep_loai(self):
        for diem, loai in [(8, "Giỏi"), (6.5, "Khá"), (5, "Trung bình"), (4.9, "Yếu")]:
            with self.subTest(diem=diem):
                self.assertEqual(xep_loai(diem), loai)

    def test_diem_khong_hop_le(self):
        with tempfile.TemporaryDirectory() as thu_muc:
            tep = Path(thu_muc) / "sinhvien.csv"
            for diem in ("11", "-1", "nan", "abc"):
                tep.write_text(f"ma_sv,ho_ten,diem_python,diem_cSDL\nSV01,An,{diem},5\n", encoding="utf-8")
                with self.subTest(diem=diem), self.assertRaises(ValueError):
                    doc_du_lieu(tep)


if __name__ == "__main__":
    unittest.main()
