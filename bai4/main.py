# Import dữ liệu sinh viên
from data.students import student_records

# Import các hàm xử lý từ các package con
from utils.string_utils import normalize_student_names
import utils.random_utils as rand_tool
from reports.report_generator import display_student_scores, export_learning_report

def main():
    while True:
        # Hiển thị Menu hệ thống
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát chương trình")
        print("====================================================")
        
        # Nhập lựa chọn và bẫy lỗi nhập chữ/ký tự lạ (Bẫy số 4)
        luon_chon = input("Chọn chức năng (1-5): ").strip()
        
        if luon_chon == "1":
            display_student_scores(student_records)
            
        elif luon_chon == "2":
            normalize_student_names(student_records)
            
        elif luon_chon == "3":
            print("\n--- SINH MÃ BÀI TẬP ---")
            ma_code = rand_tool.generate_assignment_code()
            print(f"Mã bài tập của bạn là: {ma_code}")
            
        elif luon_chon == "4":
            export_learning_report(student_records)
            
        elif luon_chon == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break # Phá vỡ vòng lặp để dừng chương trình an toàn
            
        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()