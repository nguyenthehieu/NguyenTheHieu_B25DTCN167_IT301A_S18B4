def make_passengers():
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]

def chuan_hoa_nhom(nhom):
    nhom = nhom.strip().lower()

    if nhom == "hỗ trợ đặc biệt":
        return "Hỗ trợ đặc biệt"
    elif nhom == "skyboss":
        return "SkyBoss"
    elif nhom == "thường":
        return "Thường"

    return None

def kiem_tra_ma_ve(ma_ve):
    if not isinstance(ma_ve, str):
        return False

    ma_ve = ma_ve.strip().upper()

    if len(ma_ve) != 6:
        return False

    if ma_ve[0:2] != "VJ":
        return False

    return ma_ve[2:6].isdigit()

def kiem_tra_ghe(ghe):
    if not isinstance(ghe, str):
        return False

    ghe = ghe.strip().upper()

    if len(ghe) < 2 or len(ghe) > 3:
        return False

    hang = ghe[:-1]
    chu_ghe = ghe[-1]

    if not hang.isdigit():
        return False

    if chu_ghe < "A" or chu_ghe > "F":
        return False

    hang = int(hang)

    if hang < 1 or hang > 40:
        return False

    return True

def tim_hanh_khach(passengers, ma_ve):
    ma_ve = ma_ve.strip().upper()

    for khach in passengers:
        if khach[0] == ma_ve:
            return khach

    return None

def check_in(passengers, ma_ve, nhom, ghe):
    ma_ve = ma_ve.strip().upper()
    nhom_chuan = chuan_hoa_nhom(nhom)
    ghe = ghe.strip().upper()

    if not kiem_tra_ma_ve(ma_ve):
        return False, "Mã vé phải có dạng VJ và 4 chữ số"

    if tim_hanh_khach(passengers, ma_ve) is not None:
        return False, "Hành khách đã check-in: " + ma_ve

    if nhom_chuan is None:
        return False, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"

    if not kiem_tra_ghe(ghe):
        return False, "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"

    for khach in passengers:
        if khach[2] == ghe:
            return False, "Ghế " + ghe + " đã có người"

    passengers.append([ma_ve, nhom_chuan, ghe])

    return True, "Đã check-in " + ma_ve


def khoa_so_sanh(khach):
    if khach[1] == "Hỗ trợ đặc biệt":
        uu_tien = 0
    elif khach[1] == "SkyBoss":
        uu_tien = 1
    else:
        uu_tien = 2

    hang = int(khach[2][:-1])
    chu_ghe = khach[2][-1]

    return (uu_tien, -hang, chu_ghe)

def sap_xep_hanh_khach(passengers):
    # Sao chep tung hanh khach
    danh_sach = []

    for khach in passengers:
        danh_sach.append([khach[0], khach[1], khach[2]])

    n = len(danh_sach)

    for i in range(1, n):
        key = danh_sach[i]
        j = i - 1

        while j >= 0:
            if khoa_so_sanh(danh_sach[j]) > khoa_so_sanh(key):
                danh_sach[j + 1] = danh_sach[j]
                j -= 1
            else:
                break

        danh_sach[j + 1] = key

    return danh_sach

def moi_k_hanh_khach(passengers, k):
    n = len(passengers)

    try:
        k = int(k)
    except (ValueError, TypeError):
        return None, "Số khách phải từ 1 đến " + str(n)

    if k < 1 or k > n:
        return None, "Số khách phải từ 1 đến " + str(n)

    danh_sach = sap_xep_hanh_khach(passengers)

    ket_qua = []

    for i in range(k):
        ket_qua.append(danh_sach[i])

    for khach in ket_qua:
        for i in range(len(passengers)):
            if passengers[i][0] == khach[0]:
                passengers.pop(i)
                break

    return ket_qua, None