# QUAN LY DIEM SINH VIEN - STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TAO DU LIEU 10 SINH VIEN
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

df = pd.DataFrame(data)

# 2. TINH DIEM TONG KET
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# 3. XEP LOAI SINH VIEN
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. GIAO DIEN WEB APP
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_va_ten": "Họ và tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 5. THONG KE
st.subheader("2. Thống kê kết quả")

cot1, cot2, cot3 = st.columns(3)

with cot1:
    st.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))

with cot2:
    st.metric("Điểm cao nhất", df["Tong_ket"].max())

with cot3:
    st.metric("Điểm thấp nhất", df["Tong_ket"].min())

so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()
st.write("**Số sinh viên đạt:**", so_sinh_vien_dat)

# Hien thi sinh vien cao nhat va thap nhat
st.write("**Sinh viên có điểm cao nhất:**")
st.write(df.loc[df["Tong_ket"].idxmax(), "Ho_va_ten"])

st.write("**Sinh viên có điểm thấp nhất:**")
st.write(df.loc[df["Tong_ket"].idxmin(), "Ho_va_ten"])

# 6. CHON SINH VIEN BANG SELECTBOX
st.subheader("3. Tra cứu điểm sinh viên")

ten_chon = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"]
)

sv = df[df["Ho_va_ten"] == ten_chon].iloc[0]

st.write("**Họ và tên:**", sv["Ho_va_ten"])
st.write("**Điểm chuyên cần:**", sv["Chuyen_can"])
st.write("**Điểm giữa kỳ:**", sv["Giua_ky"])
st.write("**Điểm cuối kỳ:**", sv["Cuoi_ky"])
st.write("**Điểm tổng kết:**", sv["Tong_ket"])
st.write("**Xếp loại:**", sv["Xep_loai"])

# 7. VE BIEU DO COT
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_va_ten"], df["Tong_ket"],
       color="skyblue", edgecolor="black")

ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.tick_params(axis="x", labelrotation=45)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 8. THONG TIN NGUOI TAO APP
st.divider()
st.caption("Người tạo ứng dụng: [HuynhThanhKha] | MSSV: [052206009824]")
