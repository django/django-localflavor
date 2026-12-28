from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _


class JPPostalCodeValidator(RegexValidator):
    """
    A validator for Japanese postal codes.

    Accepts 7 digits, with or without a hyphen (``XXXXXXX`` or ``XXX-XXXX``).

    .. versionadded:: 6.0
    """

    regex = r'^\d{3}-\d{4}$|^\d{7}$'
    message = _('Enter a postal code in the format XXXXXXX or XXX-XXXX.')
