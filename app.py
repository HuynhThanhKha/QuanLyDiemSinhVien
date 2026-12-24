# QUAN LY DIEM SINH VIEN - STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TẠO DATAFRAME CHỨA THÔNG TIN 10 SINH VIÊN

import pandas as pd

data = {
    "Ho_va_ten": [
        "Nguyen Van An",
        "Tran Thi Binh",
        "Le Van Cuong",
        "Pham Thi Dung",
        "Hoang Van Ha",
        "Vo Thi Lan",
        "Dang Van Minh",
        "Bui Van Nam",
        "Do Thi Phuc",
        "Nguyen Van Tuan"
    ],
    "Chuyen_can": [9, 8, 7, 10, 8, 7, 9, 6, 8, 10],
    "Giua_ky": [8, 7, 6, 9, 8, 6, 9, 5, 7, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 7, 10, 6, 8, 10]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Hiển thị bảng dữ liệu
print("BANG DU LIEU DIEM CUA 10 SINH VIEN:")
print(df.to_string(index=False))

# 2. TINH DIEM TONG KET

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# Hien thi bang du lieu co diem tong ket
print("BANG DIEM TONG KET CUA 10 SINH VIEN:")
print(df.to_string(index=False))

# 3. XEP LOAI SINH VIEN

def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"

# Them cot Xep_loai vao DataFrame
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hien thi bang diem va xep loai
print("BANG DIEM VA XEP LOAI SINH VIEN:")
print(df.to_string(index=False))

# 4. THONG KE

# 1. Tinh diem tong ket trung binh cua lop
diem_trung_binh = df["Tong_ket"].mean()
print("Diem tong ket trung binh cua lop:",
      round(diem_trung_binh, 2))

# 2. Tim sinh vien co diem tong ket cao nhat
diem_cao_nhat = df["Tong_ket"].max()
print("\nSinh vien co diem tong ket cao nhat:")
print(df.loc[df["Tong_ket"] == diem_cao_nhat,
             ["Ho_va_ten", "Tong_ket"]])

# 3. Tim sinh vien co diem tong ket thap nhat
diem_thap_nhat = df["Tong_ket"].min()
print("\nSinh vien co diem tong ket thap nhat:")
print(df.loc[df["Tong_ket"] == diem_thap_nhat,
             ["Ho_va_ten", "Tong_ket"]])

# 4. Dem so sinh vien dat (diem tong ket >= 5)
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()
print("\nSo sinh vien dat:", so_sinh_vien_dat)

# 5. TRUC QUAN HOA DIEM TONG KET

import matplotlib.pyplot as plt

ten = df["Ho_va_ten"]
diem = df["Tong_ket"]

plt.figure(figsize=(12, 6))
plt.bar(ten, diem, color="skyblue", edgecolor="black")

plt.title("Bieu do diem tong ket cua 10 sinh vien")
plt.xlabel("Ho va ten sinh vien")
plt.ylabel("Diem tong ket")

# De ten sinh vien nam ngang
plt.xticks(rotation=0, fontsize=8)

plt.ylim(0, 10)
plt.tight_layout()
plt.show()

# 6. THONG TIN NGUOI TAO APP

st.divider()
st.caption("Người tạo ứng dụng: [HuynhThanhKha] | MSSV: [052206009824]")
