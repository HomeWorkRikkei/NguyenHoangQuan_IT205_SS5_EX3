branches = int(input("Nhập số lượng chi nhánh: "))

for i in range(1, branches + 1):
    print(f"\n--- Chi nhánh {i} ---")
    total_students = 0 
    
    classes = int(input(f"Nhập số lượng lớp của Chi nhánh {i}: "))
    for j in range(1, classes + 1):
        students = int(input(f"  Nhập số học viên lớp {j}: "))
        total_students += students
        
    print(f"=> Kết quả Chi nhánh {i}: {total_students} học viên")