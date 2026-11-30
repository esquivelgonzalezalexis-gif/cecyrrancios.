from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('cantantes.html')


@app.route('/cantantes')
def cantantes():
    return render_template('cantantes.html')


@app.route('/peliculas')
def peliculas():
    return render_template('peliculas.html')


@app.route('/series')
def series():
    return render_template('series.html')


if __name__ == '__main__':
    app.run(debug=True)