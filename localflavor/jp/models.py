from django.db.models import CharField
from django.utils.translation import gettext_lazy as _

from .forms import JPPostalCodeField as JPPostalCodeFormField
from .jp_prefectures import JP_PREFECTURE_CODES, JP_PREFECTURES
from .validators import JPPostalCodeValidator


class JPPrefectureField(CharField):
    """
    A model field that stores the Japanese prefecture name in the database.

    It is represented with :data:`~localflavor.jp.jp_prefectures.JP_PREFECTURES` choices.

    .. versionadded:: 6.0
    """

    description = _('Japanese prefecture')

    def __init__(self, *args, **kwargs):
        kwargs['choices'] = JP_PREFECTURES
        kwargs['max_length'] = 9
        super().__init__(*args, **kwargs)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        del kwargs['choices']
        return name, path, args, kwargs


class JPPrefectureCodeField(CharField):
    """
    A model field that stores the two-digit Japanese prefecture code in the database.

    It is represented with :data:`~localflavor.jp.jp_prefectures.JP_PREFECTURE_CODES` choices.

    .. versionadded:: 6.0
    """

    description = _('Japanese prefecture code (two digits)')

    def __init__(self, *args, **kwargs):
        kwargs['choices'] = JP_PREFECTURE_CODES
        kwargs['max_length'] = 2
        super().__init__(*args, **kwargs)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        del kwargs['choices']
        return name, path, args, kwargs


class JPPostalCodeField(CharField):
    """
    A model field that stores the Japanese postal code in the database.

    Forms represent it as a :class:`~localflavor.jp.forms.JPPostalCodeField` field.
    Accepts 7 digits, with or without a hyphen (``XXXXXXX`` or ``XXX-XXXX``).

    .. versionadded:: 6.0
    """

    description = _('Japanese postal code')

    default_validators = [JPPostalCodeValidator()]

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('max_length', 8)
        super().__init__(*args, **kwargs)

    def formfield(self, **kwargs):
        defaults = {'form_class': JPPostalCodeFormField}
        defaults.update(kwargs)
        return super().formfield(**defaults)
