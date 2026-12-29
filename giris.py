yanlislar = dict()
def giris_yap(kullanici,sifre):

    ad = kullanici.lower()
    if yanlislar.get (ad,0) >= 3:       
        return "hesap kilitlendi"
    if sifre == "":
     return "gecersiz"
    if ad =="aleyna" and sifre == "1234" :
       yanlislar[ad] = 0
       return "başarılı"
    yanlislar[ad] = yanlislar.get(ad,0) + 1
    return "hatalı"

