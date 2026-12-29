from flask import Flask, request
from giris import giris_yap

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    sonuc = ""
    if request.method == "POST":
        sonuc = giris_yap(request.form["kullanici"], request.form["sifre"])
    return """
    <h1>Giriş</h1>
    <form method="post">
        <input name="kullanici" placeholder="Kullanıcı adı">
        <input name="sifre" type="password" placeholder="Şifre">
        <button>Giriş yap</button>
    </form>
    """ + "<p>" + sonuc + "</p>"

app.run(debug=True)