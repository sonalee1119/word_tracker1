from flask import Flask, render_template, request, redirect, url_for
import nltk

app = Flask(__name__)

# Dictionary to store word and frequency
words = {}
total_word_count = 0
total_character_count = 0
total_line_count = 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_text_page')
def add_text_page():
    return render_template('add_text.html')

@app.route('/add_text', methods=['POST'])
def add_text():
    global total_word_count, total_character_count, total_line_count
    text = request.form['text'].strip().lower()  # Get text from form
    lines = text.splitlines()  # Split the text into lines
    for line in lines:
        if line:
            total_line_count += 1
            words_in_line = line.split()
            total_word_count += len(words_in_line)
            for word in words_in_line:
                words[word] = words.get(word, 0) + 1
                total_character_count += len(word)
    return redirect(url_for('word_stats'))

@app.route('/word_stats')
def word_stats():
    return render_template('word_stats.html', words=words, total_word_count=total_word_count, total_character_count=total_character_count, total_line_count=total_line_count)

@app.route('/search_word_page')
def search_word_page():
    return render_template('search_word.html')

@app.route('/search_word', methods=['POST'])
def search_word():
    search_term = request.form['search_term'].strip().lower()
    frequency = words.get(search_term, 0)
    return render_template('search_result.html', search_term=search_term, frequency=frequency)

@app.route('/about_page')
def about_page():
    return render_template('about.html')

@app.route('/help_page')
def help_page():
    return render_template('help.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
