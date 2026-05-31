from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import BookForm

# "база даних" в пам'яті
BOOKS = [
    "1984",
    "Кобзар",
    "Гаррі Поттер"
]


def home(request):
    return render(request, "home.html", {
        "books": BOOKS,
        "books_count": len(BOOKS)
    })


def books(request):

    form = BookForm()

    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():

            title = form.cleaned_data["title"]

            # 🔥 додаємо книгу в список
            BOOKS.append(title)

            messages.success(
                request,
                f"Книгу '{title}' додано!"
            )

            return redirect("books")

        else:
            messages.error(
                request,
                "Помилка у формі!"
            )

    return render(
        request,
        "books.html",
        {
            "form": form,
            "books": BOOKS
        }
    )


def contact(request):
    return render(request, "contact.html")