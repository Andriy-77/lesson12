from flask import Flask, url_for

app = Flask(__name__)

@app.route('/')
def hello():
    return f"""
    <h1>Ласкаво просимо у світ подорожей!</h1>
    <a href='{url_for("countries")}'><button>Країни</button></a>
    <a href='{url_for("contact")}'><button>Зв'язок</button></a>
    """

@app.route("/countries")
def countries():
    return f"""
    <h1>5 цікавих місць для подорожей:</h1>
    <ul>
        <li>Париж, Франція</li>
        <li>Рим, Італія</li>
        <li>Токіо, Японія</li>
        <li>Київ, Україна</li>
        <li>Барселона, Іспанія</li>
    </ul>
    <a href='{url_for("hello")}'><button>Головна</button></a>
    <a href='{url_for("contact")}'><button>Зв'язок</button></a>
    """

@app.route("/contact")
def contact(): 
    return f"""
    <h1>Зв'яжіться з туристичним агентом</h1>
    <form>
        Ваш номер телефону: <input type="text"><br><br>
        <input type="submit" value="Надіслати">
    </form>
    <a href='{url_for("hello")}'><button>Головна</button></a>
    <a href='{url_for("countries")}'><button>Країни</button></a> 
    """

if __name__ == "__main__":
    app.run(debug=True)