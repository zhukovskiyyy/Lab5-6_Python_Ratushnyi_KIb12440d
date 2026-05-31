from django import forms


class BookForm(forms.Form):
    title = forms.CharField(
        label="Назва книги",
        max_length=100
    )

    email = forms.EmailField(
        label="Email"
    )

    category = forms.ChoiceField(
        label="Категорія",
        choices=[
            ("fiction", "Художня"),
            ("study", "Навчальна"),
            ("other", "Інше")
        ]
    )

    description = forms.CharField(
        label="Опис",
        widget=forms.Textarea
    )

    def clean_title(self):
        title = self.cleaned_data.get("title")

        if len(title) < 3:
            raise forms.ValidationError(
                "Назва має бути мінімум 3 символи"
            )

        return title