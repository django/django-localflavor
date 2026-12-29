import unittest

from django.core.exceptions import ValidationError

from localflavor.generic import validators


class TestVATINValidator(unittest.TestCase):
    validator = validators.VATINValidator()

    VALID_VATIN = 'DE284754038'

    def test_valid_vatin(self):
        self.validator(self.VALID_VATIN)

    def test_equality(self):
        self.assertEqual(validators.VATINValidator(), validators.VATINValidator())
        self.assertEqual(
            validators.VATINValidator(strict=False),
            validators.VATINValidator(strict=False),
        )
        self.assertNotEqual(
            validators.VATINValidator(), validators.VATINValidator(strict=False)
        )
        self.assertNotEqual(validators.VATINValidator(), validators.BICValidator())
        self.assertNotEqual(validators.VATINValidator(), 'DE284754038')

    def test_invalid_vatin(self):
        with self.assertRaises(ValidationError) as cm:
            self.validator('DE99999999')
        e = cm.exception
        self.assertIn("DE99999999 is not a valid VAT identification number.",  e.messages)

    def test_invalid_country_code(self):
        with self.assertRaises(ValidationError) as cm:
            self.validator('XX99999999')
        e = cm.exception
        self.assertIn("XX is not a valid country code.", e.messages)

    def test_country_specific_validation(self):
        for value in ('EL123456783', 'GB980780684', 'GBGD001'):
            with self.subTest(value=value):
                self.validator(value)

    def test_invalid_checksum(self):
        for value in ('DE284754039', 'GB980780685'):
            with self.subTest(value=value):
                with self.assertRaises(ValidationError) as cm:
                    self.validator(value)
                self.assertEqual(cm.exception.code, 'vatin')
                self.assertEqual(cm.exception.params, {'vatin': value})

    def test_format_only_validation(self):
        validator = validators.VATINValidator(strict=False)
        for value in ('DE284754039', 'GB980780685'):
            with self.subTest(value=value):
                validator(value)

    def test_format_and_country_checks(self):
        for validator in (self.validator, validators.VATINValidator(strict=False)):
            for value, code in (
                ('DE 284 754 038', 'vatin'),
                ('DE99999999', 'vatin'),
                ('de284754038', 'country_code'),
                ('XX99999999', 'country_code'),
            ):
                with self.subTest(strict=validator.strict, value=value):
                    with self.assertRaises(ValidationError) as cm:
                        validator(value)
                    self.assertEqual(cm.exception.code, code)
