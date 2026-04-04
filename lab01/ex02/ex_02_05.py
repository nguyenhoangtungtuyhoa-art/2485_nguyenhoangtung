so_gio_lam = float(input("Nhập số giờ làm việc trong tuần: "))
luong_gio = float(input("Nhập lương theo giờ làm tiêu chuẩn: "))
gio_tieu_chuan = 44
gio_vuot_chan = max(0, so_gio_lam - gio_tieu_chuan)
thuc_linh = (gio_tieu_chuan * luong_gio) + (gio_vuot_chan * luong_gio * 1.5)
print("Số tiền thực lĩnh trong tuần là: ", {thuc_linh})

