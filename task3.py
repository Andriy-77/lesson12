from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

participants = []

form_html = """
<h1>Реєстрація на подію</h1>
<form method="POST">
  Ім'я: <input name="name"><br>
  Email: <input name="email"><br>
  Час участі: 
  <select name="time">
    <option value="">--Обрати--</option>
    <option value="ранок">Ранок</option>
    <option value="день">День</option>
    <option value="вечір">Вечір</option>
  </select><br>
  <button type="submit">Зареєструватися</button>
</form>
"""

participants_html = """
<h1>Учасники</h1>
<ul>
{% for p in participants %}
<li>{{ p.name }} — {{ p.email }} — {{ p.time }}</li>
{% endfor %}
</ul>
<a href="/event_register">Назад</a>
"""
@app.route("/")
def home():
    return redirect("/event_register")

@app.route("/event_register", methods=["GET","POST"])
def event_register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        time = request.form.get("time")
        if not name or not email or not time:
            print("Заповніть усі поля!")
            return render_template_string(form_html)
        participants.append({"name":name,"email":email,"time":time})
        return redirect("/participants")
    return render_template_string(form_html)

@app.route("/participants")
def participants_view():
    return render_template_string(participants_html, participants=participants)

if __name__=="__main__":
    app.run(debug=True)

#з рендер темплейт стрінг допомагала гптшка і трохи з хтмлем, може рендер темплейт стрінг ми і проходили, але я цього не пам'ятаю
