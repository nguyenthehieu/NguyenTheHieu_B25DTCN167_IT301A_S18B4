import unittest
import subprocess
import sys
from len_may_bay import (
    make_passengers,
    kiem_tra_ma_ve,
    kiem_tra_ghe,
    chuan_hoa_nhom,
    check_in,
    sap_xep_hanh_khach,
    moi_k_hanh_khach
)

class TestVietjet(unittest.TestCase):
    # Kiem tra ma ve, nhom va ghe
    def test_du_lieu_dau_vao(self):
        self.assertTrue(kiem_tra_ma_ve("VJ1001"))
        self.assertTrue(kiem_tra_ma_ve("vj1001"))
        self.assertFalse(kiem_tra_ma_ve("VJ123"))
        self.assertFalse(kiem_tra_ma_ve("AB1234"))
        self.assertFalse(kiem_tra_ma_ve("VJ12AB"))

        self.assertTrue(kiem_tra_ghe("31F"))
        self.assertTrue(kiem_tra_ghe("25d"))
        self.assertTrue(kiem_tra_ghe("1A"))
        self.assertTrue(kiem_tra_ghe("40F"))
        self.assertFalse(kiem_tra_ghe("0A"))
        self.assertFalse(kiem_tra_ghe("41A"))
        self.assertFalse(kiem_tra_ghe("31G"))
        self.assertFalse(kiem_tra_ghe("A31"))

        self.assertEqual(chuan_hoa_nhom("thường"), "Thường")
        self.assertEqual(chuan_hoa_nhom("skyboss"), "SkyBoss")
        self.assertEqual(chuan_hoa_nhom("hỗ trợ đặc biệt"), "Hỗ trợ đặc biệt")
        self.assertIsNone(chuan_hoa_nhom("VIP"))

    # Kiem tra check-in
    def test_check_in(self):
        passengers = make_passengers()

        ket_qua, thong_bao = check_in(passengers, "vj1007", "thường", "25d")
        self.assertTrue(ket_qua)
        self.assertEqual(thong_bao, "Đã check-in VJ1007")
        self.assertEqual(passengers[-1], ["VJ1007", "Thường", "25D"])

        ket_qua, thong_bao = check_in(passengers, "vj1007", "Thường", "26A")
        self.assertFalse(ket_qua)
        self.assertEqual(thong_bao, "Hành khách đã check-in: VJ1007")

        ket_qua, thong_bao = check_in(passengers, "VJ1008", "Thường", "31f")
        self.assertFalse(ket_qua)
        self.assertEqual(thong_bao, "Ghế 31F đã có người")

        ket_qua, thong_bao = check_in(passengers, "VJ1009", "VIP", "3A")
        self.assertFalse(ket_qua)
        self.assertEqual(thong_bao, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")

        ket_qua, thong_bao = check_in(passengers, "ABC123", "Thường", "3B")
        self.assertFalse(ket_qua)
        self.assertEqual(thong_bao, "Mã vé phải có dạng VJ và 4 chữ số")

    # Kiem tra Insertion sort
    def test_sap_xep(self):
        passengers = make_passengers()
        ban_dau = [khach[:] for khach in passengers]

        ket_qua = sap_xep_hanh_khach(passengers)

        self.assertEqual(
            [khach[0] for khach in ket_qua],
            [
                "VJ1004",
                "VJ1002",
                "VJ1006",
                "VJ1005",
                "VJ1003",
                "VJ1001"
            ]
        )

        self.assertEqual(passengers, ban_dau)

    def test_cung_hang_ghe(self):
        passengers = [
            ["VJ2001", "Thường", "31F"],
            ["VJ2002", "Thường", "31A"],
            ["VJ2003", "Thường", "31C"]
        ]

        ket_qua = sap_xep_hanh_khach(passengers)
        self.assertEqual([khach[2] for khach in ket_qua], ["31A", "31C", "31F"])

    def test_thu_tu_nhom(self):
        passengers = [
            ["VJ2001", "Thường", "40A"],
            ["VJ2002", "SkyBoss", "1A"],
            ["VJ2003", "Hỗ trợ đặc biệt", "1A"]
        ]

        ket_qua = sap_xep_hanh_khach(passengers)
        self.assertEqual(
            [khach[1] for khach in ket_qua],
            ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]
        )

    # Kiem tra moi khach
    def test_moi_khach(self):
        passengers = make_passengers()

        ket_qua, loi = moi_k_hanh_khach(passengers, 2)

        self.assertIsNone(loi)
        self.assertEqual(
            [khach[0] for khach in ket_qua],
            ["VJ1004", "VJ1002"]
        )

        self.assertEqual(len(passengers), 4)
        ket_qua, loi = moi_k_hanh_khach(passengers, 0)
        self.assertEqual(loi, "Số khách phải từ 1 đến 4")
        ket_qua, loi = moi_k_hanh_khach(passengers, 5)
        self.assertEqual(loi, "Số khách phải từ 1 đến 4")
        ket_qua, loi = moi_k_hanh_khach(passengers, "abc")
        self.assertEqual(loi, "Số khách phải từ 1 đến 4")

    def test_moi_het_khach(self):
        passengers = [["VJ2001", "Thường", "10A"]]
        ket_qua, loi = moi_k_hanh_khach(passengers, 1)

        self.assertIsNone(loi)
        self.assertEqual(len(passengers), 0)
        self.assertEqual(sap_xep_hanh_khach(passengers), [])

    def test_chuong_trinh_cli(self):
        du_lieu = (
            "9\n"
            "2\n"
            "vj1007\n"
            "thường\n"
            "25d\n"
            "2\n"
            "VJ1008\n"
            "Thường\n"
            "31f\n"
            "2\n"
            "VJ1009\n"
            "VIP\n"
            "3A\n"
            "2\n"
            "ABC123\n"
            "Thường\n"
            "3B\n"
            "3\n"
            "0\n"
            "3\n"
            "abc\n"
            "3\n"
            "2\n"
            "1\n"
            "3\n"
            "4\n"
        )

        ket_qua = subprocess.run(
            [sys.executable, "main.py"],
            input=du_lieu,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5
        )

        output = ket_qua.stdout

        self.assertEqual(ket_qua.returncode, 0)
        self.assertIn("Lỗi: Chức năng không hợp lệ", output)
        self.assertIn("Đã check-in VJ1007", output)
        self.assertIn("Lỗi: Ghế 31F đã có người", output)
        self.assertIn("Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường", output)
        self.assertIn("Lỗi: Mã vé phải có dạng VJ và 4 chữ số", output)
        self.assertIn("Lỗi: Số khách phải từ 1 đến 7", output)
        self.assertIn("Mời lên máy bay:", output)

if __name__ == "__main__":
    unittest.main()