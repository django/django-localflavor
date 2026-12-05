from django.forms import ModelForm

from .models import JPPlace


class JPPlaceForm(ModelForm):

    class Meta:
        model = JPPlace
        fields = (
            'prefecture',
            'prefecture_req',
            'prefecture_default',
            'prefecture_code',
            'prefecture_code_req',
            'prefecture_code_default',
            'postal_code',
            'postal_code_req',
            'name',
        )
