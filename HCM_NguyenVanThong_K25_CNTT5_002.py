def auto_classify_performance(fuel_variance):
    """Phân loại trạng thái hiệu suất của phương tiện dựa trên mức chênh lệch nhiên liệu."""
    if fuel_variance < 0:
        return "Tiết kiệm"
    elif fuel_variance < 2:
        return "Tiêu chuẩn"
    elif fuel_variance < 8:
        return "Tiêu hao cao"
    else:
        return "Quá tải / Thất thoát"


def update_vehicle_metrics(vehicle):
    """Tính toán lượng tiêu thụ lý thuyết, độ chênh lệch và cập nhật trạng thái tự động."""
    theoretical_fuel = (vehicle["total_distance"] * vehicle["standard_rate"]) / 100
    vehicle["fuel_variance"] = vehicle["actual_fuel"] - theoretical_fuel
    vehicle["performance_status"] = auto_classify_performance(vehicle["fuel_variance"])


def display_fleet(fleet_list):
    """Hiển thị toàn bộ danh sách đội xe dưới dạng bảng được căn lề chuẩn hóa."""
    if not fleet_list:
        print("\n Danh sách đội xe hiện đang trống!")
        return
    print("\n" + "=" * 135)

    print(
        f"| {'Mã XE':<10} | {'Biển số / Tên tài xế':<25} | {'Định mức':<12} | {'Số km chạy':<15} | {'Nhiên liệu TT':<15} | {'Chênh lệch':<12} | {'Trạng thái':<25} |"
    )
    print("-" * 135)
    for vehicle in fleet_list:
        print(
            f"| {vehicle['vehicle_id']:<10} | {vehicle['driver_info']:<25} | {vehicle['standard_rate']:>12.1f} | {vehicle['total_distance']:>15,.1f} | {vehicle['actual_fuel']:>15,.1f} | {vehicle['fuel_variance']:>12.1f} | {vehicle['performance_status']:<25} |"
        )
    print("=" * 135)


def add_vehicle(fleet_list):
    """Bổ sung xe mới vào hệ thống quản lý với kiểm tra ràng buộc dữ liệu chặt chẽ."""
    print("\n==================================================")
    print("             CHỨC NĂNG: BỔ SUNG XE MỚI            ")
    print("==================================================")
    vehicle_id = input("Nhập Mã XE: ").strip()
    if not vehicle_id:
        print(" Mã xe không được để trống!")
        return
    if any(vehicle["vehicle_id"] == vehicle_id for vehicle in fleet_list):
        print(" Mã xe đã tồn tại trên hệ thống!")
        return

    driver_info = input("Nhập Biển số/Tên tài xế: ").strip()
    if not driver_info:
        print(" Thông tin tài xế không được để trống!")
        return

    while True:
        try:
            standard_rate = float(input("Định mức lý thuyết (Lít/100km): "))
            if standard_rate > 0:
                break
            print(" Định mức lý thuyết phải là số lớn hơn 0!")
        except ValueError:
            print(" Vui lòng nhập đúng định dạng số thực hoặc số nguyên!")

    while True:
        try:
            total_distance = float(input("Tổng số km đã di chuyển: "))
            if total_distance >= 0:
                break
            print(" Tổng số km phải lớn hơn hoặc bằng 0!")
        except ValueError:
            print(" Vui lòng nhập đúng định dạng số!")

    while True:
        try:
            actual_fuel = float(input("Tổng số nhiên liệu tiêu thụ thực tế: "))
            if actual_fuel >= 0:
                break
            print(" Tổng số nhiên liệu tiêu thụ phải lớn hơn hoặc bằng 0!")
        except ValueError:
            print(" Vui lòng nhập đúng định dạng số!")

    new_vehicle = {
        "vehicle_id": vehicle_id,
        "driver_info": driver_info,
        "standard_rate": standard_rate,
        "total_distance": total_distance,
        "actual_fuel": actual_fuel,
    }
    update_vehicle_metrics(new_vehicle)
    fleet_list.append(new_vehicle)
    print("Thêm phương tiện mới vào hệ thống thành công!")


def update_trip_log(fleet_list):
    """Cập nhật nhật ký hành trình."""
    print("\n==================================================")
    print("        CHỨC NĂNG: CẬP NHẬT NHẬT KÝ HÀNH TRÌNH    ")
    print("==================================================")
    if not fleet_list:
        print("[Thông báo] Danh sách đội xe hiện đang trống!")
        return
    target_id = input("Nhập Mã XE cần cập nhật: ").strip()

    for vehicle in fleet_list:
        if vehicle["vehicle_id"] == target_id:
            print(
                f"Phương tiện tìm thấy: {vehicle['vehicle_id']} - {vehicle['driver_info']}"
            )
            try:

                rate_input = input(
                    f"Nhập Định mức lý thuyết mới (Hiện tại: {vehicle['standard_rate']} - Nhấn Enter để giữ nguyên): "
                ).strip()
                if rate_input:
                    new_rate = float(rate_input)
                    if new_rate <= 0:
                        print(" Định mức lý thuyết mới phải lớn hơn 0!")
                        return
                    vehicle["standard_rate"] = new_rate

                distance_input = input(
                    f"Nhập số km đi thêm trong chuyến này (Hiện tại: {vehicle['total_distance']} - Nhấn Enter để bỏ qua): "
                ).strip()
                if distance_input:
                    added_distance = float(distance_input)
                    if added_distance < 0:
                        print(" Số km đi thêm không được là số âm!")
                        return
                    vehicle["total_distance"] += added_distance

                fuel_input = input(
                    f"Nhập nhiên liệu tiêu thụ thêm (Hiện tại: {vehicle['actual_fuel']} - Nhấn Enter để bỏ qua): "
                ).strip()
                if fuel_input:
                    added_fuel = float(fuel_input)
                    if added_fuel < 0:
                        print(" Lượng nhiên liệu thêm không được là số âm!")
                        return
                    vehicle["actual_fuel"] += added_fuel

                update_vehicle_metrics(vehicle)
                print(
                    " Đã nhập lại nhật ký hành trình và cập nhật hiệu suất thành công!"
                )
                return
            except ValueError:
                print(" Định dạng nhập vào không hợp lệ! Thao tác cập nhật bị hủy bỏ.")
                return

    print(" Hệ thống không tìm thấy mã phương tiện yêu cầu!")


def remove_vehicle(fleet_list):
    """Xóa một phương tiện khỏi danh sách quản lý sau khi xác nhận."""
    print("\n==================================================")
    print("          CHỨC NĂNG: XÓA XE KHỎI ĐỘI QUẢN LÝ      ")
    print("==================================================")
    if not fleet_list:
        print("Danh sách đội xe hiện đang trống!")
        return
    target_id = input("Nhập Mã XE cần xóa: ").strip()
    for index, vehicle in enumerate(fleet_list):
        if vehicle["vehicle_id"] == target_id:
            confirmation = (
                input(
                    f"Bạn có chắc muốn xóa phương tiện này khỏi đội xe không? (Y/N): "
                )
                .strip()
                .upper()
            )
            if confirmation == "Y":
                fleet_list.pop(index)
                print(" Đã xóa phương tiện khỏi hệ thống thành công!")
            else:
                print(" Thao tác xóa phương tiện đã được hủy.")
            return
    print("Hệ thống không tìm thấy mã phương tiện yêu cầu!")


def search_vehicle(fleet_list):
    """Tìm kiếm phương tiện"""
    print("\n==================================================")
    print("             CHỨC NĂNG: TÌM KIẾM PHƯƠNG TIỆN      ")
    print("==================================================")
    if not fleet_list:
        print(" Danh sách đội xe hiện đang trống!")
        return
    keyword = (
        input("Nhập mã xe (chính xác) hoặc tên tài xế/biển số (gần đúng): ")
        .strip()
        .lower()
    )
    search_results = []

    for vehicle in fleet_list:
        is_exact_id = vehicle["vehicle_id"].lower() == keyword
        is_partial_info = keyword in vehicle["driver_info"].lower()

        if is_exact_id or is_partial_info:
            search_results.append(vehicle)

    if search_results:
        display_fleet(search_results)
    else:
        print(" Không tìm thấy phương tiện nào phù hợp với từ khóa tìm kiếm!")


def display_statistics(fleet_list):
    """Thống kê số lượng xe phân bổ theo từng nhóm trạng thái hiệu suất."""
    print("\n==================================================")
    print("         CHỨC NĂNG: THỐNG KÊ HIỆU SUẤT HẠM ĐỘI    ")
    print("==================================================")

    statistics_summary = {
        "Tiết kiệm": 0,
        "Tiêu chuẩn": 0,
        "Tiêu hao cao": 0,
        "Quá tải / Thất thoát": 0,
    }

    for vehicle in fleet_list:

        status_key = vehicle["performance_status"].strip()
        if status_key in statistics_summary:
            statistics_summary[status_key] += 1

    print("-" * 55)
    for status, total_count in statistics_summary.items():
        print(f"| {status:<35} | {total_count:>10} xe |")
    print("-" * 55)


def force_recalculate_performance(fleet_list):
    """Tự động rà soát và cập nhật lại hiệu suất toàn bộ hạm đội."""
    print("\n==================================================")
    print("         CHỨC NĂNG: PHÂN LOẠI HIỆU SUẤT TỰ ĐỘNG   ")
    print("==================================================")
    if not fleet_list:
        print(" Danh sách trống, không có dữ liệu để rà soát hiệu suất!")
        return
    print(" Đang tiến hành rà soát lại toàn bộ danh sách đội xe")
    for vehicle in fleet_list:
        update_vehicle_metrics(vehicle)
    print(" Toàn bộ hạm đội đã được cập nhật !")
    display_fleet(fleet_list)


def main():

    fleet_list = [
        {
            "vehicle_id": "XE001",
            "driver_info": "29C-12345 (Tài A)",
            "standard_rate": 12.0,
            "total_distance": 500.0,
            "actual_fuel": 65.0,
        },
        {
            "vehicle_id": "XE004",
            "driver_info": "30E-22222 (Tài D)",
            "standard_rate": 15.0,
            "total_distance": 300.0,
            "actual_fuel": 55.0,
        },
    ]
    for vehicle in fleet_list:
        update_vehicle_metrics(vehicle)

    while True:
        print("\n==================================================")
        print("    HỆ THỐNG QUẢN LÝ HẠM ĐỘI VÀ TIÊU HAO NHIÊN LIỆU    ")
        print("==================================================")
        print("1. Hiển thị danh sách đội xe")
        print("2. Bổ sung xe mới vào đội")
        print("3. Cập nhật nhật ký hành trình")
        print("4. Xóa xe khỏi đội quản lý")
        print("5. Tìm kiếm phương tiện")
        print("6. Thống kê hiệu suất hạm đội")
        print("7. Phân loại hiệu suất tự động")
        print("8. Thoát chương trình")

        user_choice = input("Chọn chức năng: ").strip()
        if user_choice == "1":
            display_fleet(fleet_list)
        elif user_choice == "2":
            add_vehicle(fleet_list)
        elif user_choice == "3":
            update_trip_log(fleet_list)
        elif user_choice == "4":
            remove_vehicle(fleet_list)
        elif user_choice == "5":
            search_vehicle(fleet_list)
        elif user_choice == "6":
            display_statistics(fleet_list)
        elif user_choice == "7":
            force_recalculate_performance(fleet_list)
        elif user_choice == "8":
            print("Kết thúc chương trình. Hẹn gặp lại nhé!")
            break
        else:
            print(" Lựa chọn không hợp lệ! Vui lòng chọn lại từ menu.")


if __name__ == "__main__":
    main()
