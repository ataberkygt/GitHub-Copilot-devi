from flask import Flask, render_template, request, redirect, url_for, flash, session
from database import init_db, get_top_scores, add_score
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this to a random secret key

# Initialize the database
init_db()

@app.route('/')
def index():
    scores = get_top_scores()
    return render_template('index.html', scores=scores)

@app.route('/game', methods=['GET', 'POST'])
def game():
    if 'number' not in session:
        session['number'] = random.randint(1, 100)
        session['attempts'] = 0

    if request.method == 'POST':
        username = request.form.get('username')
        if username:
            session['username'] = username

        guess = request.form.get('guess')
        if guess is None or not guess.isdigit():
            flash('Please enter a valid number.')
            return redirect(url_for('game'))

        guess = int(guess)
        session['attempts'] += 1
        number_to_guess = session['number']
        if guess < number_to_guess:
            message = 'Too low! Try again.'
        elif guess > number_to_guess:
            message = 'Too high! Try again.'
        else:
            message = f'Congratulations! You guessed the number in {session["attempts"]} attempts!'
            add_score(session.get('username', 'Anonymous'), session['attempts'])
            session.pop('number', None)
            session.pop('attempts', None)
            return render_template('game.html', message=message, game_over=True)

        return render_template('game.html', message=message)

    return render_template('game.html', message='')

if __name__ == '__main__':
    app.run(debug=True)