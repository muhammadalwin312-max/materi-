from pathlib import Path
from flask import Flask, render_template, send_file

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)

@app.route("/")
def perangkat_keras():
    return render_template("pages/perangkat keras.html")

@app.route("/perangkat lunak")
def perangkat_lunak():
    return render_template("pages/perangkat lunak.html")

@app.route("/data base")
def data_base():
    return render_template("pages/data base.html")
 
@app.route("/internet")
def internet():
    return render_template("pages/internet.html")
    
@app.route("/dokumen")
def dokumen():
    return render_template("pages/dokumen.html")

@app.route("/keyboard")
def keyboard():
    return render_template("pages/keyboard.html")
    
@app.route("/mouse")
def mouse():
    return render_template("pages/mouse.html")
    
@app.route("/cpu")
def cpu():
    return render_template("pages/cpu.html")
    
@app.route("/vga")
def vga():
    return render_template("pages/vga.html")

@app.route("/microsoft windows")
def microsoft_windows():
    return render_template("pages/microsoft windows.html")
   
@app.route("/microsoft office")
def microsoft_office():
    return render_template("pages/microsoft office.html")
    
       
@app.route("/sqlite")
def sqlite():
    return render_template("pages/sqlite.html")
    
       
@app.route("/cassandra")
def cassandra():
    return render_template("pages/cassandra.html")
    
    
@app.route("/google")
def google():
    return render_template("pages/google.html")
    
@app.route("/whatsapp")
def whatsapp():
    return render_template("pages/whatsapp.html")

if __name__ == "__main__":
    app.run(debug=True)