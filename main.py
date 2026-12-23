from len_may_bay import (
    make_passengers,
    check_in,
    sap_xep_hanh_khach,
    moi_k_hanh_khach
)

def hien_thi_menu():
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")

def hien_thi_hanh_khach(passengers):
    if len(passengers) == 0:
        print("Không còn khách chờ")
        return

    danh_sach = sap_xep_hanh_khach(passengers)

    for i in range(len(danh_sach)):
        khach = danh_sach[i]

        print(f"{i + 1}. {khach[0]} | {khach[1]} | ghế {khach[2]}")

def main():
    passengers = make_passengers()

    while True:
        hien_thi_menu()

        chon = input("Chọn chức năng (1-4): ").strip()

        if chon == "1":
            hien_thi_hanh_khach(passengers)

        elif chon == "2":
            ma_ve = input("Mã vé: ")
            nhom = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            ghe = input("Ghế: ")

            thanh_cong, thong_bao = check_in(passengers, ma_ve, nhom, ghe)

            if thanh_cong:
                print(thong_bao)
            else:
                print("Lỗi: " + thong_bao)

        elif chon == "3":
            k = input("Số khách muốn mời: ")

            ket_qua, loi = moi_k_hanh_khach(passengers, k)

            if loi is not None:
                print("Lỗi: " + loi)
            else:
                danh_sach_ma = []

                for khach in ket_qua:
                    danh_sach_ma.append(khach[0])

                print("Mời lên máy bay: " + ", ".join(danh_sach_ma))

        elif chon == "4":
            print(f"Đã thoát. Số khách còn chờ: {len(passengers)}")
            break

        else:
            print("Lỗi: Chức năng không hợp lệ")

if __name__ == "__main__":
    main()