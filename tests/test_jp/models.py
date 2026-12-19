from django.db import models

from localflavor.jp.models import JPPostalCodeField, JPPrefectureCodeField, JPPrefectureField


class JPPlace(models.Model):
    prefecture = JPPrefectureField(blank=True)
    prefecture_req = JPPrefectureField()
    prefecture_default = JPPrefectureField(default='tokyo', blank=True)
    prefecture_code = JPPrefectureCodeField(blank=True)
    prefecture_code_req = JPPrefectureCodeField()
    prefecture_code_default = JPPrefectureCodeField(default='13', blank=True)
    postal_code = JPPostalCodeField(blank=True)
    postal_code_req = JPPostalCodeField()
    name = models.CharField(max_length=20)
