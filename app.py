from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    nama = request.form.get('nama')

    if not nama:
        hasil = "Nama tidak boleh kosong!"
    else:
        hasil = f"Halo, {nama}! Selamat datang di aplikasi Flask."

    return render_template('index.html', hasil=hasil)

if __name__ == '__main__':
    app.run(debug=True)
