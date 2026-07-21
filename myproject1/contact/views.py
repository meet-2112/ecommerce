from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact


def contact(request):
    print("CONTACT APP VIEW CALLED")

    if request.method == "POST":
        print(request.POST)

        Contact.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )

        print("Saved Successfully")

        messages.success(request, "Message sent successfully!")

        return redirect("contact")

    return render(request, "contact.html")