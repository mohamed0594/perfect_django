from django.shortcuts import render


# Create your views here.
def homme_page_view(request):
     context = {
          "nom" : "Yabre",
          "prenom": "Abdou Rafiou",
          "sexe": "indefini",
          "age": 23,
          "couleurs": ["black", "red","orange"],
          "est_connecte": True
     }
     return render(request, "home.html", context)


def contact_view(request):
        context = {
          "numero":"05958764",
          "email":"doumbiamohamedassorb@gmail.com",
          "lieu": "copyright"
        
     }
        return render(request, "home.html", context)


