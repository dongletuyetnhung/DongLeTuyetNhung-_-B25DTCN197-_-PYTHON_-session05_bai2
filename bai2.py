branch_count = int( input( "Nhập số lượng chi nhánh: ") ) 
class_count = int(input( "Nhập số lớp học của môi chi nhánh: "))
for branch in range(1, branch_count + 1):
    total_students = 0
    print(f"\nChi nhánh {branch}" )
    for classroom in range(1, class_count + 1): 
        student_count = int(input (f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên" )
    
    # bài toán bị lỗi cú pháp vì khai báo biến total_student bên ngoài 
    # nên tổng số học viên của từng chi nhánh bị cộng dồn lại mà 
    # không phải là tổng học sinh của từng chi nhánh
    # cách khắc phục : khai báo biến total_student bên trong vòng lặp for cha
    