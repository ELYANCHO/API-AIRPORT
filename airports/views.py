import requests
from django.shortcuts import render
from .forms import AirportForm


def airport_distance(request):

    distance = None
    error = None

    if request.method == "POST":
        form = AirportForm(request.POST)

        if form.is_valid():
            from_airport = form.cleaned_data["from_airport"].upper()
            to_airport = form.cleaned_data["to_airport"].upper()

            url = "https://airportgap.com/api/airports/distance"

            payload = {"from": from_airport, "to": to_airport}

            try:
                response = requests.post(url, json=payload)

                if response.status_code == 200:
                    data = response.json()

                    distance = {
                        "km": data["data"]["attributes"]["kilometers"],
                        "miles": data["data"]["attributes"]["miles"],
                    }

                else:
                    error = (
                        "Error de la API. Código inválido o aeropuerto no encontrado."
                    )

            except Exception:
                error = "Error al conectar con la API."

    else:
        form = AirportForm()

    return render(
        request,
        "airport_distance.html",
        {"form": form, "distance": distance, "error": error},
    )
