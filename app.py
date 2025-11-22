from flask import Flask, render_template
from db import get_all_movies

app = Flask(__name__)

@app.route('/')
def index():
    student_info = {
        'id': '68130624',
        'name': 'ปฐมทัศน์ ภูวนกุลชัย'
    }
    return render_template('index.html', student=student_info)

@app.route('/movie')
def movie():
    movies = get_all_movies()
    return render_template('movie.html', movies=movies)

if __name__ == '__main__':
    app.run(debug=True)
