
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tao du lieu sinh vien
data = {
    "Ho_va_ten": [
        "Nguyen Van An", "Tran Thi Binh",
        "Le Van Cuong", "Pham Thi Dung",
        "Hoang Van Ha", "Vo Thi Lan",
        "Dang Van Minh", "Bui Van Nam",
        "Do Thi Phuc", "Nguyen Van Tuan"
    ],
    "Chuyen_can": [9, 8, 7, 10, 8, 7, 9, 6, 8, 10],
    "Giua_ky": [8, 7, 6, 9, 8, 6, 9, 5, 7, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 7, 10, 6, 8, 10]
}

df = pd.DataFrame(data)

# 2. Tinh diem tong ket
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# 3. Xep loai sinh vien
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

# 4. Tieu de va bang diem
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

bang = df.rename(columns={
    "Ho_va_ten": "Họ và tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.subheader("Bảng điểm 10 sinh viên")
st.dataframe(bang, use_container_width=True)

# 5. Thong ke
st.subheader("Thống kê kết quả")

c1, c2, c3 = st.columns(3)
c1.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))
c2.metric("Điểm cao nhất", df["Tong_ket"].max())
c3.metric("Điểm thấp nhất", df["Tong_ket"].min())

st.write("Số sinh viên đạt:", int((df["Tong_ket"] >= 5).sum()))

st.write("Sinh viên điểm cao nhất:")
st.write(df.loc[df["Tong_ket"].idxmax(), "Ho_va_ten"])

st.write("Sinh viên điểm thấp nhất:")
st.write(df.loc[df["Tong_ket"].idxmin(), "Ho_va_ten"])

# 6. Chon sinh vien
st.subheader("Tra cứu điểm sinh viên")

ten = st.selectbox("Chọn sinh viên", df["Ho_va_ten"])
sv = df[df["Ho_va_ten"] == ten].iloc[0]

st.write("Họ và tên:", sv["Ho_va_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 7. Bieu do cot
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_va_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.tick_params(axis="x", labelrotation=45)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 8. Thong tin nguoi tao
st.divider()
st.caption("Người tạo: Huynh Thanh Kha | MSSV: 052206009824")
