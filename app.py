from flask import Flask, render_template, request

app = Flask(__name__)

# Главная страница
@app.route('/')
def home():
    return '''
    <h1>Мой первый сайт</h1>
    <form action="/hello" method="post">
        <input name="username" placeholder="Как вас зовут?">
        <button>Отправить</button>
    </form>
    '''

# Обработка данных с формы
@app.route('/hello', methods=['POST'])
def hello():
    name = request.form.get('username', 'гость')
    return f'<h2>Привет, {name}!</h2><a href="/">Назад</a>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)