import random
import string

def generate_assignment_code():
    """Sinh mã bài tập ngẫu nhiên định dạng PY-[4 ký tự chữ hoa/số]"""
    # Gom tập hợp ký tự gồm chữ in hoa và chữ số
    kho_ky_tu = string.ascii_uppercase + string.digits
    # Lấy ngẫu nhiên ra 4 ký tự
    cum_ngau_nhien = random.choices(kho_ky_tu, k=4)
    # Nối mảng ký tự thành một chuỗi liền nhau
    ma_duoi = "".join(cum_ngau_nhien)
    return f"PY-{ma_duoi}"