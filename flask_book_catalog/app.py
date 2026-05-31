from flask import Flask, render_template, request, redirect, url_for, flash
from forms import BookForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'

BOOKS = ["1984", "Кобзар", "Гаррі Поттер"]


@app.route('/')
def home():
    return render_template("home.html", books=BOOKS)


@app.route('/books', methods=['GET', 'POST'])
def books():

    form = BookForm()

    if form.validate_on_submit():

        title = form.title.data

        BOOKS.append(title)

        flash(f"Книгу '{title}' додано!", "success")

        return redirect(url_for('books'))

    return render_template("books.html", form=form, books=BOOKS)


@app.route('/contact')
def contact():
    return render_template("contact.html")


if __name__ == '__main__':
    app.run(debug=True)