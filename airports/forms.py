from django import forms


class AirportForm(forms.Form):
    from_airport = forms.CharField(label="Aeropuerto Origen", max_length=3)

    to_airport = forms.CharField(label="Aeropuerto Destino", max_length=3)

    def clean(self):
        cleaned_data = super().clean()
        from_airport = cleaned_data.get("from_airport")
        to_airport = cleaned_data.get("to_airport")

        if from_airport and to_airport:
            if len(from_airport) != 3 or len(to_airport) != 3:
                raise forms.ValidationError(
                    "Los códigos IATA deben tener exactamente 3 letras."
                )

            if from_airport.upper() == to_airport.upper():
                raise forms.ValidationError(
                    "El aeropuerto origen y destino no pueden ser iguales."
                )

        return cleaned_data
