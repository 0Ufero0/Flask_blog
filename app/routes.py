from flask import render_template
from app import app

@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Michael'}
    posts = [
        {
            'author': {'username': 'John'},
            'body': 'Beautiful day in Glasgow!'
        },
        {
            'author': {'username': 'Kenny'},
            'body': 'Cmon Rangers!'
        }
    ]
    return render_template('index.html', title='Home', user=user, posts=posts)
