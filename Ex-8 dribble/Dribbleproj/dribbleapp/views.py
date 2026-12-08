from django.shortcuts import render


def home(request):
    # Step 10: renders the Dribbble landing page template.
    # home.html extends base.html, so both files must be in yourapp/templates/
    return render(request, "home.html")