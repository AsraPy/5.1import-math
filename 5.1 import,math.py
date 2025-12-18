import math
print("برنامه محاسبه ريشه و توان")
print("1.محاسبه ريشه دوم")
print("2.محاسبه توان")
choice = input("(1يا2)يک گزينه را انتخاب کنيد:")

if choice == "1":
    num = float(input("يک عدد وارد کنيد:"))
    if num < 0:
        print("عدد منفي است نمي توان ريشه دوم گرفت.")
    else:
        result = math.sqrt(num)
        print(f"ريشه دوم{num}برابر است با {result}")
        
elif choice == "2":
    base = float(input("عدد پايه:"))
    exponent = float(input("توان:"))
    result = math.pow(base,exponent)
    print(f"{exponent}به توان{result}برابر است با{base}")
else:
  print("گزينه نامعتبر!")
           
