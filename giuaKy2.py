

import json
import os

if os.path.exists("data.json"):
    with open("data.json", "r", encoding="utf-8") as f:
        data_list = json.load(f)
else:
    data_list = [
        {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
    ]
def tinh_diem_tb(sv):
    return round(
        (sv["diem_toan"] + sv["diem_ly"] + sv["diem_hoa"]) / 3,
        2
    )

def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yeu"
    elif diem_tb < 7:
        return "Trung Binh"
    elif diem_tb < 8:
        return "Kha"
    else:
        return "Gioi"
while True:
    choice=input('''
                1.Hiển thị danh sách sinh viên						
                2.Thêm mới sinh viên							
                3.Cập nhật thông tin sinh viên			
                4.Xoá sinh viên								
                5.Tìm kiếm sinh viên							
                6.Sắp xếp danh sách sinh viên					
                7.Thống kê điểm TB							
                8.Liệt kê sinh viên có điểm TB cao nhất / thấp nhất			
                9.Phân loại học lực sinh viên	
                10.Thoát
                 
                 ''')
    match choice:
        case '1':
           
            print(
                f"{'STT':<5}|"
                f"{'ID':<10}|"
                f"{'TEN':<25}|"
                f"{'TOAN':<10}|"
                f"{'LY':<10}|"
                f"{'HOA':<10}|"
                f"{'TB':<10}|"
                f"{'XEP LOAI':<15}|"
                )

            for i, sv in enumerate(data_list, 1):
                print(
                    f"{i:<5}|"
                    f"{sv['id']:<10}|"
                    f"{sv['ten']:<25}|"
                    f"{sv['diem_toan']:<10}|"
                    f"{sv['diem_ly']:<10}|"
                    f"{sv['diem_hoa']:<10}|"
                    f"{sv['diem_tb']:<10}|"
                    f"{sv['xep_loai']:<15}|"
                )
        case '2':
            ma = input("Ma SV: ")

            if any(sv["id"] == ma for sv in data_list):
                print("Ma sinh vien da ton tai")
            else:
                toan = float(input("Diem toan: "))
                ly = float(input("Diem ly: "))
                hoa = float(input("Diem hoa: "))

                if not (0 <= toan <= 10 and
                        0 <= ly <= 10 and
                        0 <= hoa <= 10):
                    print("Diem khong hop le")
                else:
                    sv = {
                        "id": ma,
                        "ten": input("Ten: "),
                        "diem_toan": toan,
                        "diem_ly": ly,
                        "diem_hoa": hoa
                    }

                    sv["diem_tb"] = tinh_diem_tb(sv)
                    sv["xep_loai"] = xep_loai(sv["diem_tb"])

                    data_list.append(sv)
        
        case '3':
            ma = input("Nhap ma SV: ")

            for sv in data_list:
                if sv["id"].upper() == ma.upper():

                    sv["diem_toan"] = float(input("Toan moi: "))
                    sv["diem_ly"] = float(input("Ly moi: "))
                    sv["diem_hoa"] = float(input("Hoa moi: "))

                    sv["diem_tb"] = tinh_diem_tb(sv)
                    sv["xep_loai"] = xep_loai(sv["diem_tb"])

                    print("Cap nhat thanh cong")
                    break
            else:
                print("Khong tim thay")
        case '4':
            ma = input("Nhap ma SV can xoa: ")

            for sv in data_list:
                if sv["id"] == ma:

                    xac_nhan = input(
                        "Ban co chac muon xoa? (y/n): "
                    )

                    if xac_nhan.lower() == "y":
                        data_list.remove(sv)
                        print('đã xóa thành công ')

                    break
        case '5':
            print("\n--- TÌM KIẾM SINH VIÊN ---")
            print("1. Tìm theo Mã SV")
            print("2. Tìm theo Tên")

            opt = input("Chọn cách tìm: ")

            if opt == "1":
                ma = input("Nhập mã SV: ").lower()

                found = False
                for sv in data_list:
                    if sv["id"].lower() == ma:
                        print(sv)
                        found = True

                if not found:
                    print("Không tìm thấy sinh viên")

            elif opt == "2":
                ten = input("Nhập tên cần tìm: ").lower()

                found = False
                for sv in data_list:
                    if ten in sv["ten"].lower():
                        print(sv)
                        found = True

                if not found:
                    print("Không tìm thấy sinh viên")

            else:
                print("Lựa chọn không hợp lệ")
        case '6':
            print("\n--- SẮP XẾP DANH SÁCH ---")
            print("1. Theo điểm TB giảm dần")
            print("2. Theo tên A-Z")

            opt = input("Chọn cách sắp xếp: ")

            if opt == "1":
                data_list.sort(key=lambda x: x["diem_tb"], reverse=True)
                print("Đã sắp xếp theo điểm TB giảm dần")

            elif opt == "2":
                data_list.sort(key=lambda x: x["ten"].lower())
                print("Đã sắp xếp theo tên A-Z")

            else:
                print("Lựa chọn không hợp lệ")
        case '7':
            gioi = kha = tb = yeu = 0

            for sv in data_list:

                match sv["xep_loai"]:
                    case "Gioi":
                        gioi += 1
                    case "Kha":
                        kha += 1
                    case "Trung Binh":
                        tb += 1
                    case "Yeu":
                        yeu += 1

            print("Gioi:", gioi)
            print("Kha:", kha)
            print("TB:", tb)
            print("Yeu:", yeu)
        case '8':
            sv_max = max(
                data_list,
                key=lambda x: x["diem_tb"]
            )

            sv_min = min(
                data_list,
                key=lambda x: x["diem_tb"]
            )

            print("Cao nhat:", sv_max)
            print("Thap nhat:", sv_min)
        case '9':
            print("\n--- PHÂN LOẠI HỌC LỰC ---")

            for sv in data_list:
                sv["xep_loai"] = xep_loai(sv["diem_tb"])

                print(
                    f"{sv['id']} | "
                    f"{sv['ten']} | "
                    f"TB: {sv['diem_tb']} | "
                    f"{sv['xep_loai']}"
                )
        case '10':
            print('thoát')
            break
        case _:
            print('lỗi  hãy nhập lại lựa chọn (1-10):')
            