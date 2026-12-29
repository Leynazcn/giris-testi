import pytest
from giris import giris_yap, yanlislar


@pytest.fixture(autouse=True)
def defteri_temizle():
    yanlislar.clear()

def test_hesap_kilitlenir():
    assert giris_yap("aleyna","5678") == "hatalı"
    assert giris_yap("aleyna","9765") == "hatalı"
    assert giris_yap("aleyna","0752") == "hatalı"
    assert giris_yap("aleyna","1234") == "hesap kilitlendi" 

def test_doğru_giris():
    assert giris_yap("aleyna","1234") == "başarılı"

def test_yanlis_giris():
    assert giris_yap("aleyna","5678")=="hatalı"   

def test_bos_sifre():
    assert giris_yap("aleyna", "") =="gecersiz" 

def test_buyuk_harf():
    assert giris_yap("Aleyna","1234")=="başarılı"  

def test_hesap_kilitlenir():
    assert giris_yap("aleyna","5678") == "hatalı"
    assert giris_yap("aleyna","9765") == "hatalı"
    assert giris_yap("aleyna","0752") == "hatalı"
    assert giris_yap("aleyna","1234") == "hesap kilitlendi" 

def test_dogrudan_sonra_kilit():
    assert giris_yap("aleyna","1234") == "başarılı"
    assert giris_yap("aleyna","5678") == "hatalı"
    assert giris_yap("aleyna","9765") == "hatalı"
    assert giris_yap("aleyna","0752") == "hatalı"
    assert giris_yap("aleyna","1234") == "hesap kilitlendi"

def test_sayac_sifirlanir():
    assert giris_yap("aleyna", "5678") == "hatalı"
    assert giris_yap("aleyna", "9765") == "hatalı"
    assert giris_yap("aleyna", "1234") == "başarılı"
    assert giris_yap("aleyna", "0752") == "hatalı"
    assert giris_yap("aleyna", "1234") == "başarılı"