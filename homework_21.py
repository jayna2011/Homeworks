#tapsrma1
try:
    jas = int(input("Jasinizdi kiritin: "))
    print("szdn jasiniz:", jas)
except ValueError:
    print("Qatelik: jasinizdi tek san mn korsetn")
 #tapsrma-2
try:
    a = int(input("1-sandi kiritin:  "))
    b = int(input("2-sandi kiritin:  "))
    print("Natiyje:", a / b)
except ZeroDivisionError:
    print("Qatelik: sandi nolge boliw mumkin emes!")
#tapsrma3
miyweler = ["alma", "banan", "anar", "juzim", "shaptali"]

try:
    index = int(input("Index kiritin: "))
    print("siz tanlagan miywe: ", miyweler)
except IndexError:
    print("Qatelik bunday index joq' 0 den 4 geshekem san kiritn")
except ValueError:
    print("Qatelik iltimas indexti san mn kiritn")   

 #tapsrma4
hazirgi_jil = 2026

try:
     tuwilgan_jil = int(input("Tuwilgan jiliniz: "))
     if tuwilgan_jil > hazirgi_jil:
         print("Tuwilgan jiliniz qate!")
     else:
         print("Sizdin jasiniz:", hazirgi_jil  - tuwilgan_jil)
except ValueError:
    print("Qatelik: jildi san mn kiritn")   
     

   
