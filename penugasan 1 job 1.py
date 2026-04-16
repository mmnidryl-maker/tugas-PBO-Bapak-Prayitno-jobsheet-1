berat = float(input("masukan berat badan anda :" "kg"))
tinggi = float(input("masukan tinggi badan anda (dalam meter):"))
x = ((tinggi*tinggi))
BMI = berat/x
if BMI < 18.5 :
    print("underweight")
elif BMI > 18.5 and BMI < 24.9 :
    print("normal")
else:
    print("overweight")