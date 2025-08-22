from flask import Flask, redirect, abort
import random 

app = Flask(__name__)

movies = {
    1: "Inception",
    2: "The Matrix",
    3: "Interstellar",
    4: "Avatar",
    5: "The Dark Knight"
}

@app.route('/')
def home_page():
    return """
 <h1>Популярні фільми</h1>
    <ul>
        <li><a href='/movie/1'>Inception</a></li>
        <li><a href='/movie/2'>The Matrix</a></li>
        <li><a href='/movie/3'>Interstellar</a></li>
        <li><a href='/movie/4'>Avatar</a></li>
        <li><a href='/movie/5'>The Dark Knight</a></li>
    </ul>
    <a href='/random'>Випадковий фільм</a>
    """

@app.route("/movie/<int:id>")
def movie(id):
    if id not in movies:
        abort(404)
    return f"""
    <h1>{movies[id]}</h1>
    <p>Опис фільму {movies[id]}</p>
    <a href='/'>На головну сторінку</a>
    """

@app.route("/random")
def random_movie():
    movie_id = random.choice(list(movies.keys()))
    return redirect(f"/movie/{movie_id}")

if __name__ == "__main__":
    app.run(debug=True)