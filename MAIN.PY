students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def input_score_safe(subject_name):
    while True:
        score_in = input(f"Nhập điểm {subject_name}: ").strip()
        if validate_score(score_in):
            return float(score_in)
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for idx, student in enumerate(student_list, start=1):
        print(f"{idx}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue
        if find_student_by_id(student_list, student_id) is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip()
        if not name:
            print("Tên học viên không hợp lệ, không được để trống!")
        else:
            name = name.title()
            break

    math_score = input_score_safe("Toán")
    english_score = input_score_safe("Anh")

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student = find_student_by_id(student_list, student_id)

    if student is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    student["math_score"] = input_score_safe("Toán")
    student["english_score"] = input_score_safe("Anh")
    print("Cập nhật điểm thi thành công!")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        average_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(average_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average_score} | Xếp loại: {rank}")

def main():
    while True:
        display_menu()
        choice = input("Lựa chọn của bạn (1-5): ").strip()

        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()