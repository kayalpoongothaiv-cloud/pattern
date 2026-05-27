from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    text = ""
    pattern = ""
    positions = []

    if request.method == 'POST':
        text = request.form['text']
        pattern = request.form['pattern']

        for i in range(len(text) - len(pattern) + 1):
            if text[i:i+len(pattern)] == pattern:
                positions.append(i)

    return render_template(
        'index.html',
        text=text,
        pattern=pattern,
        positions=positions
    )

# Important for Vercel
app = app