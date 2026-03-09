from flask import Flask


app = Flask(__name__)

@app.route("/")
def name():
    return "Миссия Колонизация Марса"


@app.route("/index")
def devis():
    return "И на Марсе будут яблони цвести!"


@app.route("/promotion")
def promotion():
    return """<p> Человечество вырастает из детства. </p>
<p> Человечеству мала одна планета. </p>
<p> Мы сделаем обитаемыми безжизненные пока планеты. </p>
<p> И начнем с Марса! </p>
<p> Присоединяйся!  </p>"""


@app.route("/image_mars")
def image():
    html_code = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Привет, Марс!</title>
    </head>
    <body>
        <h1>Жди нас, Марс!</h1>
        <img src="static/images/Mars.png" alt="Марс">
        <p>Вот она какая, красная планета</p>
    </body>
    </html>
    """
    return html_code


@app.route("/promotion_image")
def promotion_image():
    html_code = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Привет, Марс!</title>
        <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta1/dist/css/bootstrap.min.css"
        integrity="sha384-giJF6kkoqNQ00vy+HMDP7azOuL0xtbfIcaT9wjKHr8RbDVddVHyTfAAsrekwKmP1"
        crossorigin="anonymous">
    </head>
    <body>
        <h1> <font color="red">Жди нас, Марс!</font> </h1>
        <img src="static/images/Mars.png" alt="Марс">
                <p style="background-color: #d3d3d3;">
            Человечество вырастает из детства.
        </p>
                <p style="background-color: #c8e6c9;">
            Человечеству мала одна планета.
        </p>
                <p style="background-color: #d3d3d3;">
            Мы сделаем обитаемыми безжизненные пока планеты.
        </p>
                <p style="background-color: #fff9c4;">
            И начнем с Марса!
        </p>
                <p style="background-color: #f8bbd0;">
            Присоединяйся!
        </p>
    </body>
    </html>
    """
    return html_code


if __name__ == "__main__":
    app.run(port=8080, host="127.0.0.1", debug=True)