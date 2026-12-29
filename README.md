# Giriş Testi

Python ile yazılmış küçük bir giriş sayfası ve otomatik testleri.

![Tarayıcı giriş sayfasını kendi kendine deniyor](giris-testi_gif.gif)

Tarayıcı sayfayı kendi kendine deniyor: doğru şifre, 3 yanlış şifre, sonra kilitlenen hesap.

## Kurallar

- Doğru bilgilerle giriş yapılır, kullanıcı adında büyük/küçük harf fark etmez.
- Yanlış şifrede "hatalı", boş şifrede "gecersiz" cevabı verilir.
- 3 yanlış denemeden sonra hesap kilitlenir, doğru şifreyle bile girilemez.
- Doğru giriş, yanlış deneme sayısını sıfırlar.

## Dosyalar

- `giris.py`: giriş kuralları
- `sayfa.py`: Flask ile giriş sayfası
- `test_giris.py`: kuralların testleri (pytest, 7 test)
- `test_sayfa.py`: tarayıcı testleri (Playwright, 2 test)

## Kurulum

```
pip install -r requirements.txt
python -m playwright install chromium
```

## Çalıştırma

Önce siteyi aç:

```
python sayfa.py
```

Site açıkken ikinci bir terminalde testleri çalıştır:

```
python -m pytest -v
```

Kullanıcı adı ve şifre sadece deneme amaçlıdır.
