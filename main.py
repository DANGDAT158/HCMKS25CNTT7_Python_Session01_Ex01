import random

# =========================
# NHẬP THÔNG TIN BỆNH NHÂN
# =========================

ten_benh_nhan = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")

nam_sinh = int(input("Nhập năm sinh: "))
so_dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")

trieu_chung = input("Nhập triệu chứng ban đầu: ")

chi_phi_kham = float(input("Nhập chi phí khám: "))

print("tên bệnh nhân: ",ten_benh_nhan)
print("giới tính: ",gioi_tinh)
print("năm sinh: ",nam_sinh)
print("số điện thoại: ",so_dien_thoai)
print("email: ", email)
print("triệu chứng: ",trieu_chung)
print("chi phí: ",chi_phi_kham)