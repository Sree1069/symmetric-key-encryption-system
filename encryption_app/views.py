from django.shortcuts import render
from .algorithms import aes, des, tdes, blowfish, twofish, rc6, serpent, mars

def start_page(request):
    return render(request, "start.html")


def encrypt_view(request):
    result = ""
    text = ""
    key = ""
    algo_name = ""
    action = ""   # ✅ FIX: initialize action

    if request.method == "POST":
        text = request.POST.get("text")
        key = request.POST.get("key")
        algo_name = request.POST.get("algorithm")
        action = request.POST.get("action")

        algos = {
            "aes": aes,
            "des": des,
            "tdes": tdes,
            "blowfish": blowfish,
            "twofish": twofish,
            "rc6": rc6,
            "serpent": serpent,
            "mars": mars,
        }

        selected_algo = algos.get(algo_name)

        if selected_algo:
            try:
                if action == "encrypt":
                    result = selected_algo.encrypt(text, key)

                elif action == "decrypt":
                    result = selected_algo.decrypt(text, key)

            except Exception:
                result = "❌ Invalid input or key!"

    # ✅ SAFE return
    return render(request, "home.html", {
        "result": result,
        "text": result if action == "encrypt" else text,
        "key": key,
        "algorithm": algo_name
    })