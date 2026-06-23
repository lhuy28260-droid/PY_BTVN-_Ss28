# models.py
from abc import ABC, abstractmethod

# ======================================================================
# 2.1. ABSTRACT BASE CLASS: BaseLesson
# ======================================================================
class BaseLesson(ABC):
    # Class Attributes
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10  # Điểm kinh nghiệm cơ bản

    def __init__(self, lesson_code, title):
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
        
        self.lesson_code = lesson_code
        # Gọi qua setter để tự động in hoa và xóa khoảng trắng thừa ngay khi khởi tạo
        self.title = title
        # Private Attribute: Đóng gói thời lượng bài học
        self.__duration_minutes = 0

    # --- SETTER & GETTER CHUẨN HÓA TIÊU ĐỀ BÀI HỌC ---
    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        """Tự động chuẩn hóa: In hoa và xóa các khoảng trắng thừa vớ vẩn"""
        cleaned_title = " ".join(value.strip().split())
        self._title = cleaned_title.upper()

    # --- PROPERTY (READ-ONLY FOR DURATION) ---
    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def _update_duration(self, minutes):
        """Phương thức protected nội bộ cho phép các lớp con cộng dồn thời lượng"""
        if minutes > 0:
            self.__duration_minutes += minutes

    def _set_duration_directly(self, minutes):
        """Phương thức hỗ trợ thay đổi trực tiếp thời lượng nếu cần"""
        if minutes >= 0:
            self.__duration_minutes = minutes

    # --- ABSTRACT METHODS ---
    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    # --- OPERATOR OVERLOADING (NẠP CHỒNG TOÁN TỬ) ---
    def __add__(self, other):
        """Cộng thời lượng (duration_minutes) của hai bài học bất kỳ"""
        if isinstance(other, BaseLesson):
            return self.duration_minutes + other.duration_minutes
        return NotImplemented

    def __lt__(self, other):
        """So sánh xem thời lượng bài học này có ngắn hơn bài học kia không"""
        if isinstance(other, BaseLesson):
            return self.duration_minutes < other.duration_minutes
        return NotImplemented

    # --- STATIC & CLASS METHODS ---
    @staticmethod
    def validate_lesson_code(lesson_code):
        """Kiểm tra mã bài học đầu vào phải bắt đầu bằng chữ 'LMS' và đúng 10 ký tự"""
        return isinstance(lesson_code, str) and len(lesson_code) == 10 and lesson_code.startswith("LMS")

    @classmethod
    def update_base_points(cls, new_points):
        """Cập nhật điểm kinh nghiệm cơ bản áp dụng cho toàn hệ thống"""
        cls.base_completion_points = new_points


# ======================================================================
# 2.2. SUBCLASS 1: VideoLesson (Bài học dạng Video)
# ======================================================================
class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, title, video_quality="1080p"):
        super().__init__(lesson_code, title)
        self.video_quality = video_quality
        self.view_count = 0  # Số lượt học viên đã xem

    # Ghi đè phương thức (Method Overriding)
    def calculate_completion_score(self):
        """Điểm hoàn thành = base_completion_points + (duration_minutes * 0.5)"""
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data):
        """Cập nhật độ phân giải video hoặc cập nhật tiêu đề bài học"""
        if "video_quality" in new_data:
            self.video_quality = new_data["video_quality"]
        if "duration_minutes" in new_data:
            self._set_duration_directly(new_data["duration_minutes"])

    # Instance Method đặc thù
    def play_video(self):
        """Giả lập học viên nhấn xem bài học, tự động tăng view_count và cộng thời lượng"""
        self.view_count += 1
        self._update_duration(1) # Xem video tăng thời lượng tích lũy thực tế lên 1 phút


# ======================================================================
# 2.3. SUBCLASS 2: CodingChallenge (Bài tập lập trình)
# ======================================================================
class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code, title, number_of_testcases=5, difficulty_multiplier=1.0):
        super().__init__(lesson_code, title)
        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    # Ghi đè phương thức (Method Overriding)
    def calculate_completion_score(self):
        """Điểm hoàn thành = base_completion_points * number_of_testcases * difficulty_multiplier"""
        return self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data):
        """Thay đổi hoặc bổ sung thêm số lượng testcase hoặc hệ số độ khó"""
        if "number_of_testcases" in new_data:
            self.number_of_testcases = new_data["number_of_testcases"]
        if "difficulty_multiplier" in new_data:
            self.difficulty_multiplier = new_data["difficulty_multiplier"]
        if "duration_minutes" in new_data:
            self._set_duration_directly(new_data["duration_minutes"])


# ======================================================================
# 2.4. MULTIPLE INHERITANCE SUBCLASS: HybridAssessment (Bài kiểm tra tổng hợp)
# ======================================================================
class HybridAssessment(VideoLesson, CodingChallenge):
    """
    Dòng bài học lai cao cấp kế thừa từ cả VideoLesson và CodingChallenge.
    Tuân thủ đúng quy tắc MRO của Python để giải quyết xung đột phương thức.
    """
    def __init__(self, lesson_code, title, video_quality="1080p", number_of_testcases=5, difficulty_multiplier=1.0):
        # Gọi trực tiếp constructor lớp tổ tiên BaseLesson để tránh lỗi tham số MRO
        BaseLesson.__init__(self, lesson_code, title)
        
        # Thiết lập các thuộc tính đặc thù từ 2 nhánh cha độc lập
        self.video_quality = video_quality
        self.view_count = 0
        
        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    def calculate_completion_score(self):
        """
        Tích hợp đồng thời cả cơ chế tính điểm dựa trên thời lượng video của VideoLesson
        lẫn hệ số nhân độ khó dựa trên số lượng testcase từ CodingChallenge.
        """
        score_from_video = VideoLesson.calculate_completion_score(self)
        score_from_coding = CodingChallenge.calculate_completion_score(self)
        return score_from_video + score_from_coding

    def update_content(self, new_data):
        """Cập nhật dữ liệu gộp tổng hợp qua điều hướng tường minh lớp cha"""
        VideoLesson.update_content(self, new_data)
        CodingChallenge.update_content(self, new_data)