def tinh_tong_so_chan(danh_sach):
    tong = 0
    for so in danh_sach:
        if so % 2 == 0:
            tong += so
    return tong

input_list = input("Nhập danh sách số nguyên, cách nhau bởi dấu phẩy: ")
numbers = list(map(int, input_list.split(',')))

tong_chan = tinh_tong_so_chan(numbers)
print("Tổng các số chẵn trong danh sách là:", tong_chan)
