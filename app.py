from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
db = SQLAlchemy(app)
migrate = Migrate(app, db)


class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    text = db.Column(db.Text, nullable=False)
    subtitle = db.Column(db.String(300), default="")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/notes")
def notes_page():
    notes = Notes.query.order_by(Notes.id).all()
    return render_template("notes.html", notes=notes)


@app.route("/add", methods=["POST"])
def add_note():
    title = request.form.get("title")
    subtitle = request.form.get("subtitle")
    text = request.form.get("text")
    if title and text:
        note = Notes(title=title, subtitle=subtitle or "", text=text)
        db.session.add(note)
        db.session.commit()
    return redirect(url_for("notes_page"))


if __name__ == "__main__":
    with app.app_context():
        if Notes.query.count() == 0:
            topics = [
                Notes(title="Урок 1. Продвинутый Python",
                      subtitle="ООП и абстрактные классы",
                      text="Изучили ООП: абстрактные классы, синглтон через метакласс и работу с API DummyJSON."),
                Notes(title="Урок 2. Асинхронное и многопоточное программирование",
                      subtitle="Потоки и пакеты",
                      text="Скачивали данные многопоточно через ThreadPoolExecutor, делили категории на пакеты."),
                Notes(title="Урок 3. SQLAlchemy",
                      subtitle="ORM и связи таблиц",
                      text="Создали таблицы категорий, брендов, товаров и заказов с внешними ключами, сохранили данные в БД."),
                Notes(title="Урок 4. Flask и базы данных",
                      subtitle="Flask-SQLAlchemy и миграции",
                      text="Подключили БД к Flask-приложению, настроили сохранение данных из формы и миграцию с добавлением колонки subtitle."),
            ]
            db.session.add_all(topics)
            db.session.commit()
    app.run(debug=True)
