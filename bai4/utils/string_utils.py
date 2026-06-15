def normalize_student_names(records):
    """Chuẩn hóa họ tên sinh viên loại bỏ khoảng trắng thừa"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for row in records:
        ten_tho = row["name"]
        # .split() tự động gom nhóm và loại bỏ mọi khoảng trắng thừa đầu, cuối, giữa
        danh_sach_tu = ten_tho.split()
        # Nối lại bằng 1 khoảng trắng duy nhất và viết hoa chữ cái đầu
        ten_chuan_hoa = " ".join(danh_sach_tu).title()
        # Cập nhật lại dữ liệu gốc
        row["name"] = ten_chuan_hoa
        print(f"{row['student_id']}: {row['name']}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")