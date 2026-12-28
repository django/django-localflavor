"""Pakistani-specific Form helpers."""

import re

from django.core.exceptions import ValidationError
from django.forms.fields import CharField, RegexField, Select
from django.utils.translation import gettext_lazy as _

from .pk_states import STATE_CHOICES

POSTCODE_DIGITS_RE = re.compile(r'^(\d{5})$')
CNIC_RE = re.compile(r'^(?P<area>\d{5})[- ]?(?P<serial>\d{7})[- ]?(?P<check>\d)$')


class PKPostCodeField(RegexField):
    """
    Pakistani post code field.

    Assumed to be 5 digits.
    """

    default_error_messages = {
        'invalid': _('Enter a 5 digit postcode.'),
    }

    def __init__(self, **kwargs):
        super().__init__(POSTCODE_DIGITS_RE, **kwargs)


class PKStateSelect(Select):
    """A Select widget that uses a list of Pakistani states/territories as its choices."""

    def __init__(self, attrs=None):
        super().__init__(attrs, choices=STATE_CHOICES)


class PKCNICField(CharField):
    """
    A form field for the Pakistani Computerized National Identity Card (CNIC) number.

    The CNIC number is issued by NADRA and has 13 digits, usually written as
    XXXXX-XXXXXXX-X. The field accepts the digits with dashes, with spaces or
    without separators, and normalizes the value to XXXXX-XXXXXXX-X.

    Checks the following rules:

        * Conforms to the XXXXX-XXXXXXX-X format (13 digits).
        * The first digit (the region code) is not zero.

    The same 13-digit number appears on the Smart National Identity Card (SNIC),
    the NICOP and the Form-B (Child Registration Certificate).

    .. versionadded:: 6.0
    """

    default_error_messages = {
        'invalid': _('Enter a valid CNIC number in XXXXX-XXXXXXX-X format.'),
    }

    def clean(self, value):
        value = super().clean(value)
        if value in self.empty_values:
            return self.empty_value

        match = CNIC_RE.match(value.strip())
        if not match or match.group('area')[0] == '0':
            raise ValidationError(self.error_messages['invalid'], code='invalid')

        return '%s-%s-%s' % (match.group('area'), match.group('serial'), match.group('check'))
