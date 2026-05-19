print(" BLOOD DONOR SCREENING SYSTEM -")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# Hệ thống kiểm tra điều kiện hiến máu
if donor_age > 18 or donor_weight > 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:   
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    

# Toán tử logic bị sử dụng sai là "or"
# Toán tử and và or khác nhau ở điểm
# Toán tử and sẽ kiểm tra cả 2 điều kiện , nếu cả 2 cùng đúng thì in ra true, và chỉ cần 1 điều kiện sai sẽ in ra false
# Toán tử or sẽ trả về  true nếu 1 trong 2 điều kiện đúng

print(" BLOOD DONOR SCREENING SYSTEM -")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# Hệ thống kiểm tra điều kiện hiến máu
if donor_age > 18 and donor_weight > 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:   
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    if donor_age< 18 :
        print("Not old enough")
    if  donor_weight < 50: 
        print("Not heavy enough")   