a = int(input("masukan angka sesuka anda :"))
if a % 2 == 0:
    print("genap nih pasti")
else:
    print("ganjal nih eh ganjil deh")
if a == 2 :
    print("kalo ini mah plus prima spesial boy")
else:
    for i in range(2, a):
        if a % i == 0:
            break
    else:
        print("prima juga boy")