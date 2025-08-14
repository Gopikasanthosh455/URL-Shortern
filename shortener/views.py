from django.shortcuts import render, redirect
from django.http import HttpResponse
import random
import string

# Temporary in-memory storage for shortened URLs
url_mapping = {}

def home(request):
    short_url = None

    if request.method == "POST":
        long_url = request.POST.get("long_url")

        # Generate a random short code
        short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        # Save the mapping of short code to long URL
        url_mapping[short_code] = long_url

        # Build the full shortened URL
        short_url = request.build_absolute_uri(f'/{short_code}')

    # Render the home template with the shortened URL (if generated)
    return render(request, "shortener/home.html", {"short_url": short_url})

def redirect_url(request, short_code):
    # Look up the original long URL from the short code
    long_url = url_mapping.get(short_code)
    if long_url:
        return redirect(long_url)
    else:
        return HttpResponse("Invalid or expired URL", status=404)
