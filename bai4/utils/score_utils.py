def calculate_average(scores):
    """Tính điểm trung bình và bẫy các lỗi dữ liệu điểm"""
    if not isinstance(scores, list) or len(scores) == 0:
        return 0.0
        
    tong_diem = 0
    so_luong_hop_le = 0
    
    for diem in scores:
        # Bẫy dữ liệu điểm không hợp lệ (Bẫy số 3)
        if isinstance(diem, (int, float)):
            tong_diem += diem
            so_luong_hop_le += 1
            
    if so_luong_hop_le == 0:
        return 0.0
        
    return tong_diem / so_luong_hop_le

def classify_student(average):
    """Phân loại học lực sinh viên dựa trên điểm trung bình"""
    if average >= 8.0:
        return "Giỏi"
    elif 6.5 <= average < 8.0:
        return "Khá"
    elif 5.0 <= average < 6.5:
        return "Trung bình"
    else:
        return "Yếu"