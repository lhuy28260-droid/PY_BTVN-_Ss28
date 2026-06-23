from abc import ABC, abstractmethod

# =====================================================================
# CỔNG THANH TOÁN ĐỐI TÁC (MINH HỌA DUCK TYPING & BẪY 4)
# =====================================================================
class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.emp_code}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang thiết lập đường truyền bảo mật kết nối Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.emp_code}.")

class FaultyBankService:
    """Class lỗi cố tình không định nghĩa hàm transfer_salary để kiểm tra Bẫy số 4"""
    def wrong_method_name(self, employee, amount):
        pass


# Hàm toàn cục xử lý giải ngân qua Duck Typing (Có cấu trúc phòng thủ Bẫy số 4)
def execute_payroll(payment_service, employee, amount):
    try:
        # BẪY 4: Kiểm tra xem đối tượng truyền vào có hàm transfer_salary hay không
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")


# =====================================================================
# CORE CLASSES LOGIC (TÍNH ĐÓNG GÓI, TRỪU TƯỢNG, ĐA KẾ THỪA, OVERLOADING)
# =====================================================================
class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __new__(cls, *args, **kwargs):
        # BẪY 1: Ngăn chặn lập trình viên cố tình khởi tạo trực tiếp đối tượng từ BaseEmployee
        if cls is BaseEmployee:
            raise TypeError("Không thể khởi tạo đối tượng trực tiếp từ lớp trừu tượng BaseEmployee! Hãy sử dụng các lớp con.")
        return super().__new__(cls)

    def __init__(self, emp_code, full_name, **kwargs):
        super().__init__(**kwargs) 
        if not self.validate_employee_code(emp_code):
            raise ValueError("Mã nhân sự không hợp lệ!")
        
        self.emp_code = emp_code
        self.full_name = full_name 
        self.__working_hours = 0  # Private Attribute

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        if not value or not isinstance(value, str):
            self._full_name = "UNKNOWN"
            return
        words = value.strip().split()
        self._full_name = " ".join(words).upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        # BẪY 2: Số giờ làm việc nạp vào không được nhỏ hơn hoặc bằng 0
        if hours <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    # Operator Overloading (Có cấu trúc phòng thủ Bẫy số 3)
    def __add__(self, other):
        # BẪY 3: Kiểm tra xem đối tượng đối ứng có kế thừa từ BaseEmployee hay không
        if isinstance(other, BaseEmployee):
            return self.working_hours + other.working_hours
        return NotImplemented

    def __lt__(self, other):
        # BẪY 3: Kiểm tra xem đối tượng đối ứng có kế thừa từ BaseEmployee hay không
        if isinstance(other, BaseEmployee):
            return self.working_hours < other.working_hours
        return NotImplemented

    @staticmethod
    def validate_employee_code(emp_code):
        return str(emp_code).startswith("RKE") and len(str(emp_code)) == 10


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name, teaching_slots=0, **kwargs):
        super().__init__(emp_code=emp_code, full_name=full_name, **kwargs)
        self.teaching_slots = teaching_slots

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        # BẪY 2: Kiểm tra số liệu đầu vào của KPI
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        print(f"[KPI] Cập nhật tiến độ khung chương trình giảng dạy đạt: {progress}%")

    def conduct_class(self):
        # Đứng lớp 1 ca tính thêm 2 giờ làm việc (Hàm nội bộ sẽ tự check hours > 0 thông qua Bẫy 2)
        self._add_working_hours(2)
        self.teaching_slots += 1


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name, kpi_target=100000000, **kwargs):
        super().__init__(emp_code=emp_code, full_name=full_name, **kwargs)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        # BẪY 2: Doanh số nạp vào bắt buộc phải lớn hơn 0
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name, teaching_slots=0, kpi_target=200000000):
        super().__init__(emp_code=emp_code, full_name=full_name, teaching_slots=teaching_slots, kpi_target=kpi_target)

    def calculate_salary(self):
        base_salary = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * 500000
        admission_bonus = self.revenue_generated * 0.05
        return base_salary + teaching_bonus + admission_bonus

    def update_kpi(self, teaching_progress=None, admission_progress=None):
        # Kích hoạt kiểm tra Bẫy 2 riêng biệt cho từng mảng KPI
        if teaching_progress is not None:
            if teaching_progress <= 0:
                raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
            Lecturer.update_kpi(self, teaching_progress)
        if admission_progress is not None:
            if admission_progress <= 0:
                raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
            AdmissionStaff.update_kpi(self, admission_progress)


# =====================================================================
# GIAO DIỆN ĐIỀU KHIỂN CLI MENU (ĐÃ TOÀN DIỆN 7 CHỨC NĂNG)
# =====================================================================
def main():
    employees = []
    current_employee = None

    # Nhân sự đối ứng mặc định để phục vụ test tính năng Overloading ở Câu 5
    dummy_emp = Lecturer(emp_code="RKE0999999", full_name="NGUYEN VAN AN")
    dummy_emp.conduct_class()
    dummy_emp._add_working_hours(178) 
    employees.append(dummy_emp)

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()

        # CHỨC NĂNG 1: TUYỂN DỤNG
        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("0. BaseEmployee (Kiểm tra lỗi Thử nghiệm Bẫy 1)")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            sub_choice = input("Chọn loại nhân sự (0-3): ").strip()

            if sub_choice == "0":
                try:
                    # THỬ NGHIỆM BẪY 1: Khởi tạo lớp trừu tượng trực tiếp
                    invalid_obj = BaseEmployee("RKE0000000", "TEST ABSTRACT")
                except TypeError as e:
                    print(f"\n[BẪY 1 ĐÃ CHẶN]: {e}")
                continue
            
            if sub_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ!")
                continue

            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            full_name = input("Nhập họ và tên: ")

            try:
                if sub_choice == "1":
                    emp = Lecturer(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif sub_choice == "2":
                    emp = AdmissionStaff(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif sub_choice == "3":
                    emp = HybridManager(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Quản lý Hybrid thành công!")

                employees.append(emp)
                current_employee = emp
                print(f"Tên nhân sự: {current_employee.full_name}")
            except ValueError:
                print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")

        # CHỨC NĂNG 2: XEM THÔNG TIN & MRO
        elif choice == "2":
            if current_employee is None:
                print("[LỖI] Chưa có nhân sự active!")
                continue

            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {type(current_employee).__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.full_name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            
            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,} VND")
            
            print(f"Danh sách MRO để kiểm tra kỹ thuật đa kế thừa:")
            print(" -> ".join([cls.__name__ for cls in type(current_employee).__mro__]))

        # CHỨC NĂNG 3: CẬP NHẬT CÔNG NHẬT & KPI (TÍNH ĐA HÌNH + BẪY 2)
        elif choice == "3":
            if current_employee is None:
                print("[LỖI] Chưa có nhân sự active!")
                continue

            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task = input("Chọn tác vụ (1-2): ").strip()

            try:
                if task == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: +2 giờ.")
                    else:
                        print("[LỖI] Nhân sự hiện tại không có chức năng đứng lớp!")
                elif task == "2":
                    if isinstance(current_employee, HybridManager):
                        t_prog = input("Nhập tiến độ giảng dạy lớp học (%): ").strip()
                        a_prog = input("Nhập doanh số hợp đồng mới mang về (VND): ").strip()
                        current_employee.update_kpi(
                            teaching_progress=int(t_prog) if t_prog else None,
                            admission_progress=int(a_prog) if a_prog else None
                        )
                        print("Cập nhật KPI thành công!")
                    elif isinstance(current_employee, Lecturer):
                        prog = int(input("Nhập tiến độ giảng dạy lớp học (%): ").strip())
                        current_employee.update_kpi(prog)
                    elif isinstance(current_employee, AdmissionStaff):
                        prog = int(input("Nhập giá trị doanh số hợp đồng mới mang về: ").strip())
                        current_employee.update_kpi(prog)
                        print("Cập nhật KPI thành công!")
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,} VND.")
            except ValueError as e:
                # KIỂM SOÁT BẪY 2: Đánh chặn số liệu <= 0
                print(f"\n[BẪY 2 ĐÃ CHẶN]: {e}")

        # CHỨC NĂNG 4: TỔNG HỢP QUỸ LƯƠNG
        elif choice == "4":
            if current_employee is None:
                print("[LỖI] Chưa có nhân sự active!")
                continue

            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(f"Nhân sự: {current_employee.full_name} (Loại: {type(current_employee).__name__})")
            print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,} VND")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
            
            base_salary_total = current_employee.working_hours * current_employee.base_salary_rate
            print(f"Lương cứng tính theo giờ: {base_salary_total:,} VND")
            
            bonus = current_employee.calculate_salary() - base_salary_total
            print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {bonus:,} VND")
            print(f"Tổng lương thực nhận tháng này: {current_employee.calculate_salary():,} VND")

        # CHỨC NĂNG 5: OVERLOADING (AN TOÀN VỚI BẪY 3)
        elif choice == "5":
            if current_employee is None:
                print("[LỖI] Chưa có nhân sự active!")
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print("1. So sánh với nhân sự chuẩn hệ thống (Nguyễn Văn An)")
            print("2. Thử nghiệm so sánh với kiểu dữ liệu lạ (Chuỗi string - Bẫy 3)")
            test_type = input("Chọn tác vụ test (1-2): ").strip()

            if test_type == "1":
                # Chạy overloading thông thường với object hợp lệ
                if current_employee < dummy_emp:
                    print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
                else:
                    print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A KHÔNG ÍT HƠN nhân sự B.")
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm của cả 2 nhân sự là: {current_employee + dummy_emp} giờ.")
            elif test_type == "2":
                # THỬ NGHIỆM BẪY 3: Cộng/So sánh một đối tượng nhân viên với một chuỗi String lạ
                weird_data = "100 hours"
                print(f"Đang tiến hành thử nghiệm so sánh Employee với một chuỗi: '{weird_data}'")
                
                # Khi trả về NotImplemented, Python tự biết quăng lỗi TypeError có kiểm soát để bảo vệ hệ thống
                try:
                    result = current_employee < weird_data
                except TypeError:
                    print("\n[BẪY 3 ĐÃ CHẶN THÀNH CÔNG]: Hệ thống đã từ chối so sánh và trả về trạng thái NotImplemented an toàn!")

        # CHỨC NĂNG 6: CHI TRẢ LƯƠNG DUCK TYPING (AN TOÀN VỚI BẪY 4)
        elif choice == "6":
            if current_employee is None:
                print("[LỖI] Chưa có nhân sự active!")
                continue

            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Chi trả thử nghiệm qua cổng lỗi chưa liên thông (Bẫy 4)")
            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()
            
            amount = current_employee.calculate_salary()
            
            if bank_choice == "1":
                service = VietcombankCorporateService()
            elif bank_choice == "2":
                service = TechcombankCorporateService()
            elif bank_choice == "3":
                # Khởi tạo instance lỗi thiếu hàm của cổng thanh toán trung gian
                service = FaultyBankService()
            else:
                print("Cổng ngân hàng không hỗ trợ!")
                continue
                
            print(f"Nhập số tiền giải ngân: {int(amount)}")
            
            try:
                # Kích hoạt thực thi cổng payroll Duck Typing
                execute_payroll(service, current_employee, amount)
            except AttributeError as e:
                # KIỂM SOÁT BẪY 4: Đánh sập lỗi AttributeError từ Duck Typing và định hình lại thông báo chuẩn hóa
                print(f"\n[BẪY 4 ĐÃ CHẶN]: {e}")

        # CHỨC NĂNG 7: THOÁT
        elif choice == "7":
            print("\nCảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 7.")


if __name__ == "__main__":
    main()

