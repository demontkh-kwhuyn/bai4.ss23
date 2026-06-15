from datetime import datetime
from colorama import Fore, Style, init
from utils.score_utils import calculate_average, classify_student

# Khởi chạy thư viện màu sắc colorama
init(autoreset=True)

def display_student_scores(records):
    """Chức năng 1: Hiển thị bảng điểm sinh viên"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, row in enumerate(records, start=1):
        dtb = calculate_average(row["scores"])
        xep_loai = classify_student(dtb)
        
        # Căn lề trái 15 ký tự cho tên sinh viên nhìn cho thẳng cột đẹp mắt
        print(f"{i}. [{row['student_id']}] {row['name']:<15} | Điểm: {row['scores']} | ĐTB: {dtb:.2f} - {xep_loai}")
    print("-" * 33)

def export_learning_report(records):
    """Chức năng 4: Thống kê và xuất báo cáo ra file txt"""
    if not records:
        # Sử dụng màu đỏ cảnh báo nếu rỗng dữ liệu
        print(Fore.RED + "Hệ thống chưa có dữ liệu sinh viên.")
        return

    tong_sv = len(records)
    dat_yeu_cau = 0
    can_cai_thien = 0

    for row in records:
        dtb = calculate_average(row["scores"])
        if dtb >= 5.0:
            dat_yeu_cau += 1
        else:
            can_cai_thien += 1

    # Ghi dữ liệu ra file text
    thoi_gian_tao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write("=== BÁO CÁO HỌC TẬP RIKKEI ACADEMY ===\n")
        f.write(f"Thời gian xuất báo cáo: {thoi_gian_tao}\n")
        f.write(f"Tổng số sinh viên: {tong_sv}\n")
        f.write(f"Số sinh viên đạt yêu cầu (ĐTB >= 5.0): {dat_yeu_cau}\n")
        f.write(f"Số sinh viên cần cải thiện (ĐTB < 5.0): {can_cai_thien}\n")

    # Hiển thị ra màn hình theo mẫu
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {tong_sv}")
    print(f"Số sinh viên đạt yêu cầu: {dat_yeu_cau}")
    print(f"Số sinh viên cần cải thiện: {can_cai_thien}")
    # In thông báo thành công bằng chữ màu xanh lục (GREEN) theo yêu cầu đề bài
    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")