# main.py
from models import BaseLesson, VideoLesson, CodingChallenge, HybridAssessment

# ======================================================================
# CÁC CLASS ĐỐI TÁC ĐÁM MÂY ĐỘC LẬP (PHỤC VỤ DUCK TYPING CHỨC NĂNG 6)
# ======================================================================
class AWSS3Cloud:
    def upload_lesson(self, lesson):
        print(f"[AWS S3 Storage]: Đang thiết lập kết nối bảo mật đến cụm máy chủ...")
        print(f"[AWS S3 Storage]: Đồng bộ thành công bài học mã {lesson.lesson_code}.")
        return True

class GoogleDriveCloud:
    def upload_lesson(self, lesson):
        print(f"[Google Drive API]: Đang phân tích luồng dữ liệu tải lên...")
        print(f"[Google Drive API]: Tạo bản sao lưu thành công cho bài học: '{lesson.title}'.")
        return True


# ======================================================================
# ĐỊNH NGHĨA CÁC HÀM XỬ LÝ NGHIỆP VỤ INTERFACE
# ======================================================================
def create_new_lesson(lessons):
    """Chức năng 1: Khởi tạo bài học mới."""
    print("\n--- CHỌN LOẠI BÀI HỌC KHỞI TẠO ---")
    print("1. Video Lesson (Bài học Video Lý Thuyết)")
    print("2. Coding Challenge (Bài tập Thực Hành Code)")
    print("3. Hybrid Assessment (Bài Kiểm Tra Tổng Hợp)")
    
    type_choice = input("Chọn loại bài học (1-3): ").strip()
    if type_choice not in ['1', '2', '3']:
        print("Lựa chọn loại bài học không hợp lệ!")
        return None

    lesson_code = input("Nhập mã bài học 10 ký tự: ").strip()
    
    # Static Method kiểm tra định dạng mã
    if not BaseLesson.validate_lesson_code(lesson_code):
        print("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
        return None

    # Kiểm tra trùng mã bài học
    for les in lessons:
        if les.lesson_code.upper() == lesson_code.upper():
            print("Lỗi: Mã bài học này đã tồn tại trên hệ thống!")
            return None

    title_input = input("Nhập tiêu đề bài học: ").strip()
    
    new_lesson = None
    if type_choice == '1':
        new_lesson = VideoLesson(lesson_code, title_input)
        print("Khởi tạo bài học Video thành công!")
    elif type_choice == '2':
        new_lesson = CodingChallenge(lesson_code, title_input)
        print("Khởi tạo bài học Thực Hành Code thành công!")
    elif type_choice == '3':
        new_lesson = HybridAssessment(lesson_code, title_input)
        print("Khởi tạo bài học Kiểm Tra Tổng Hợp thành công!")

    if new_lesson:
        lessons.append(new_lesson)
        print(f"Tiêu đề bài học: {new_lesson.title}")
        return new_lesson
    return None


def view_lesson_info(current_lesson):
    """Chức năng 2: Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)"""
    if not current_lesson:
        print("\nHệ thống chưa có thông tin bài học. Vui lòng khởi tạo bài học ở Chức năng 1 trước.")
        return

    print("\n--- THÔNG TIN BÀI HỌC HIỆN TẠI ---")
    print(f"Loại bài học: {current_lesson.__class__.__name__}")
    print(f"Nền tảng: {current_lesson.platform_name}")
    print(f"Mã bài học: {current_lesson.lesson_code}")
    print(f"Tiêu đề bài học: {current_lesson.title}")
    print(f"Thời lượng bài học: {current_lesson.duration_minutes} phút")

    # Kiểm tra thuộc tính động
    if hasattr(current_lesson, 'video_quality'):
        print(f"Chất lượng video: {current_lesson.video_quality}")
    if hasattr(current_lesson, 'number_of_testcases'):
        print(f"Số lượng testcase lập trình: {current_lesson.number_of_testcases} bài")

    print("\n[MRO - Thứ tự phân giải phương thức]:")
    mro_list = [cls.__name__ for cls in current_lesson.__class__.__mro__]
    print(" -> ".join(mro_list))


def modify_lesson_content(current_lesson):
    """Chức năng 3: Cập nhật thời lượng & Nội dung bài học (Tính đa hình)"""
    if not current_lesson:
        print("\nHệ thống chưa có thông tin bài học. Vui lòng khởi tạo ở Chức năng 1 trước.")
        return

    print("\n--- CẬP NHẬT NỘI DUNG BÀI HỌC (TÍNH ĐA HÌNH) ---")
    print(f"Bài học đang chọn: [{current_lesson.lesson_code}] - {current_lesson.title}")
    
    new_data = {}
    new_title = input("Nhập tiêu đề bài học mới (Bỏ trống nếu giữ nguyên): ").strip()
    if new_title:
        current_lesson.title = new_title

    try:
        new_duration = input("Nhập tổng thời lượng bài học mới (phút) (Bỏ trống nếu giữ nguyên): ").strip()
        if new_duration:
            mins = int(new_duration)
            if mins < 0:
                print("Lỗi: Thời lượng không được là số âm!")
                return
            new_data["duration_minutes"] = mins
    except ValueError:
        print("Lỗi: Thời lượng nhập vào phải là số nguyên!")
        return

    # Thu thập dữ liệu theo cấu trúc lớp đối tượng đặc thù
    if isinstance(current_lesson, HybridAssessment):
        quality = input("[Hybrid] Nhập độ phân giải video mới (Bỏ trống nếu giữ nguyên): ").strip()
        if quality: new_data["video_quality"] = quality
        try:
            tc = input("[Hybrid] Nhập số lượng testcase mới (Bỏ trống nếu giữ nguyên): ").strip()
            if tc: new_data["number_of_testcases"] = int(tc)
            mul = input("[Hybrid] Nhập hệ số độ khó mới (Bỏ trống nếu giữ nguyên): ").strip()
            if mul: new_data["difficulty_multiplier"] = float(mul)
        except ValueError:
            print("Lỗi: Dấu cấu hình hybrid nhập vào không hợp lệ!")
            return
    elif hasattr(current_lesson, 'video_quality'):
        quality = input("Nhập độ phân giải video mới (Bỏ trống nếu giữ nguyên): ").strip()
        if quality: new_data["video_quality"] = quality
    elif hasattr(current_lesson, 'number_of_testcases'):
        try:
            tc = input("Nhập số lượng testcase mới (Bỏ trống nếu giữ nguyên): ").strip()
            if tc: new_data["number_of_testcases"] = int(tc)
            mul = input("Nhập hệ số độ khó mới (Bỏ trống nếu giữ nguyên): ").strip()
            if mul: new_data["difficulty_multiplier"] = float(mul)
        except ValueError:
            print("Lỗi: Cấu hình bài tập code không hợp lệ!")
            return

    # Thực thi đa hình
    current_lesson.update_content(new_data)
    print(">> [CẬP NHẬT] Nội dung bài học đã được đồng bộ hóa thành công!")


def show_completion_score(current_lesson):
    """Chức năng 4: Xem chi tiết điểm thưởng hoàn thành bài học (Tính đa hình)"""
    if not current_lesson:
        print("\nHệ thống chưa có thông tin bài học. Vui lòng khởi tạo ở Chức năng 1 trước.")
        return

    print("\n--- ĐIỂM THƯỞNG HOÀN THÀNH BÀI HỌC (TÍNH ĐA HÌNH) ---")
    print(f"Mã bài học  : {current_lesson.lesson_code}")
    print(f"Tiêu đề     : {current_lesson.title}")
    print(f"Thời lượng  : {current_lesson.duration_minutes} phút")
    print(f"Điểm cơ bản : {current_lesson.base_completion_points} điểm")
    
    total_score = current_lesson.calculate_completion_score()
    print(f">> Tổng điểm thưởng tích lũy khi hoàn thành: {total_score:,.1f} điểm EXP.")


def compare_and_merge_lessons(current_lesson, lessons):
    """Chức năng 5: Kiểm tra gộp thời lượng & So sánh độ dài bài học (Overloading)"""
    if not current_lesson:
        print("\nHệ thống chưa có thông tin bài học. Vui lòng khởi tạo ở Chức năng 1 trước.")
        return
    if len(lessons) < 2:
        print("\nHệ thống cần ít nhất 2 bài học trong danh sách để so sánh.")
        return

    print("\n--- GỘP THỜI LƯỢNG & SO SÁNH ĐỘ DÀI BÀI HỌC (OVERLOADING) ---")
    print(f"Bài học hiện tại (A): [{current_lesson.lesson_code}] - {current_lesson.title} ({current_lesson.duration_minutes} phút)")
    
    target_code = input("Nhập mã bài học đối ứng (B) từ danh sách: ").strip().upper()
    if target_code == current_lesson.lesson_code.upper():
        print("Lỗi: Không thể chọn so sánh với chính bài học hiện tại!")
        return
        
    target_lesson = None
    for les in lessons:
        if les.lesson_code.upper() == target_code:
            target_lesson = les
            break
            
    if not target_lesson:
        print("Lỗi: Không tìm thấy mã bài học đối ứng trong hệ thống!")
        return
        
    print(f"Bài học đối ứng (B): [{target_lesson.lesson_code}] - {target_lesson.title} ({target_lesson.duration_minutes} phút)")
    
    # Thực thi Operator Overloading
    if current_lesson < target_lesson:
        compare_result = "NGẮN HƠN"
    elif target_lesson < current_lesson:
        compare_result = "DÀI HƠN"
    else:
        compare_result = "BẰNG NHAU VỀ THỜI LƯỢNG VỚI"
        
    print(f"[Kết quả So sánh (__lt__)]: Thời lượng bài học A {compare_result} bài học B.")
    
    total_duration = current_lesson + target_lesson
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời lượng gộp của cả hai bài học là: {total_duration} phút.")


def sync_to_cloud_platform(cloud_client, lesson):
    """Hàm toàn cục chứng minh cấu trúc Duck Typing"""
    try:
        success = cloud_client.upload_lesson(lesson)
        if success:
            print(">> Xác thực Duck Typing thành công! Bài giảng đã được đẩy lên Cloud.")
    except AttributeError:
        print("Lỗi: Đối tác đám mây không tương thích hoặc thiếu phương thức upload_lesson!")


def handle_cloud_sync(current_lesson):
    """Chức năng 6: Đồng bộ bài giảng lên Nền tảng Đám mây (Duck Typing)"""
    if not current_lesson:
        print("\nHệ thống chưa có thông tin bài học. Vui lòng khởi tạo ở Chức năng 1 trước.")
        return

    print("\n--- ĐỒNG BỘ BÀI GIẢNG LÊN NỀN TẢNG ĐÁM MÂY (DUCK TYPING) ---")
    print("1. Đồng bộ lên Amazon Web Services (AWS)")
    print("2. Đồng bộ lên Google Drive Cloud Storage")
    
    cloud_choice = input("Chọn nền tảng lưu trữ đám mây (1-2): ").strip()
    if cloud_choice == '1':
        client = AWSS3Cloud()
    elif cloud_choice == '2':
        client = GoogleDriveCloud()
    else:
        print("Lựa chọn nền tảng không hợp lệ!")
        return
        
    sync_to_cloud_platform(client, current_lesson)


# ======================================================================
# VÒNG LẶP ĐIỀU HƯỚNG CHÍNH CỦA CHƯƠNG TRÌNH
# ======================================================================
def main():
    lessons = []
    current_lesson = None
    
    # Khởi tạo sẵn một đối tượng Hybrid mặc định có thời lượng 45 phút giống kịch bản mẫu
    mock_lesson = HybridAssessment("LMS0012345", "huong dan oop python")
    mock_lesson._set_duration_directly(45)
    lessons.append(mock_lesson)
    current_lesson = mock_lesson
    
    while True:
        print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
        print("1. Khởi tạo bài học mới (Chọn loại bài học nội dung)")
        print("2. Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Cập nhật thời lượng & Nội dung bài học (Tính đa hình)")
        print("4. Xem chi tiết điểm thưởng hoàn thành bài học")
        print("5. Kiểm tra gộp thời lượng & So sánh độ dài bài học (Overloading)")
        print("6. Đồng bộ bài giảng lên Nền tảng Đám mây (Duck Typing)")
        print("7. Thoát chương trình")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()
        
        if choice == '1':
            inserted = create_new_lesson(lessons)
            if inserted:
                current_lesson = inserted
        elif choice == '2':
            view_lesson_info(current_lesson)
        elif choice == '3':
            modify_lesson_content(current_lesson)
        elif choice == '4':
            show_completion_score(current_lesson)
        elif choice == '5':
            compare_and_merge_lessons(current_lesson, lessons)
        elif choice == '6':
            handle_cloud_sync(current_lesson)
        elif choice == '7':
            print("\nCảm ơn bạn đã sử dụng hệ thống Rikkei Academy LMS Simulator Pro!")
            print("Hẹn gặp lại trong các phiên làm việc tiếp theo.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 7.")

if __name__ == "__main__":
    main()