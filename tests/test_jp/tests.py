from django.core.exceptions import ValidationError
from django.db.migrations.serializer import serializer_factory
from django.test import TestCase

from localflavor.jp import forms
from localflavor.jp.models import JPPostalCodeField, JPPrefectureCodeField, JPPrefectureField
from localflavor.jp.validators import JPPostalCodeValidator

from .forms import JPPlaceForm
from .models import JPPlace


class JPLocalFlavorTests(TestCase):

    def setUp(self):
        self.form = JPPlaceForm({
            'prefecture': 'kanagawa',
            'prefecture_req': 'tokyo',
            'prefecture_code': '14',
            'prefecture_code_req': '13',
            'postal_code': '251-0032',
            'postal_code_req': '1000001',
            'name': 'Fujisawa',
        })

    def test_get_display_methods(self):
        """Test that the get_*_display() methods are added to the model instances."""
        place = self.form.save()
        self.assertEqual(place.get_prefecture_display(), 'Kanagawa')
        self.assertEqual(place.get_prefecture_req_display(), 'Tokyo')
        self.assertEqual(place.get_prefecture_code_display(), 'Kanagawa')
        self.assertEqual(place.get_prefecture_code_req_display(), 'Tokyo')
        self.assertEqual(place.postal_code, '2510032')
        self.assertEqual(place.postal_code_req, '1000001')

    def test_required(self):
        """Test that required JP model fields throw appropriate errors."""
        form = JPPlaceForm({'prefecture': 'kanagawa', 'name': 'Place in JP'})
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors['prefecture_req'], ['This field is required.'])
        self.assertEqual(form.errors['prefecture_code_req'], ['This field is required.'])
        self.assertEqual(form.errors['postal_code_req'], ['This field is required.'])

    def test_errors(self):
        form = JPPlaceForm({
            'prefecture': 'invalid',
            'prefecture_req': 'invalid',
            'prefecture_code': '99',
            'prefecture_code_req': '99',
            'postal_code': '2510-032',
            'postal_code_req': '25100321',
            'name': 'name',
        })
        self.assertFalse(form.is_valid())
        choice_invalid = ['Select a valid choice. invalid is not one of the available choices.']
        code_invalid = ['Select a valid choice. 99 is not one of the available choices.']
        postal_invalid = ['Enter a postal code in the format XXXXXXX or XXX-XXXX.']
        self.assertEqual(form.errors['prefecture'], choice_invalid)
        self.assertEqual(form.errors['prefecture_req'], choice_invalid)
        self.assertEqual(form.errors['prefecture_code'], code_invalid)
        self.assertEqual(form.errors['prefecture_code_req'], code_invalid)
        self.assertEqual(form.errors['postal_code'], postal_invalid)
        self.assertEqual(form.errors['postal_code_req'], postal_invalid)

    def test_field_blank_option(self):
        """Test that the empty option is rendered for optional prefecture fields."""
        prefecture_select_html = """\
<select name="prefecture" id="id_prefecture">
<option value="">---------</option>
<option value="hokkaido">Hokkaido</option>
<option value="aomori">Aomori</option>
<option value="iwate">Iwate</option>
<option value="miyagi">Miyagi</option>
<option value="akita">Akita</option>
<option value="yamagata">Yamagata</option>
<option value="fukushima">Fukushima</option>
<option value="ibaraki">Ibaraki</option>
<option value="tochigi">Tochigi</option>
<option value="gunma">Gunma</option>
<option value="saitama">Saitama</option>
<option value="chiba">Chiba</option>
<option value="tokyo">Tokyo</option>
<option value="kanagawa" selected="selected">Kanagawa</option>
<option value="niigata">Niigata</option>
<option value="toyama">Toyama</option>
<option value="ishikawa">Ishikawa</option>
<option value="fukui">Fukui</option>
<option value="yamanashi">Yamanashi</option>
<option value="nagano">Nagano</option>
<option value="gifu">Gifu</option>
<option value="shizuoka">Shizuoka</option>
<option value="aichi">Aichi</option>
<option value="mie">Mie</option>
<option value="shiga">Shiga</option>
<option value="kyoto">Kyoto</option>
<option value="osaka">Osaka</option>
<option value="hyogo">Hyogo</option>
<option value="nara">Nara</option>
<option value="wakayama">Wakayama</option>
<option value="tottori">Tottori</option>
<option value="shimane">Shimane</option>
<option value="okayama">Okayama</option>
<option value="hiroshima">Hiroshima</option>
<option value="yamaguchi">Yamaguchi</option>
<option value="tokushima">Tokushima</option>
<option value="kagawa">Kagawa</option>
<option value="ehime">Ehime</option>
<option value="kochi">Kochi</option>
<option value="fukuoka">Fukuoka</option>
<option value="saga">Saga</option>
<option value="nagasaki">Nagasaki</option>
<option value="kumamoto">Kumamoto</option>
<option value="oita">Oita</option>
<option value="miyazaki">Miyazaki</option>
<option value="kagoshima">Kagoshima</option>
<option value="okinawa">Okinawa</option>
</select>"""
        self.assertHTMLEqual(str(self.form['prefecture']), prefecture_select_html)

        prefecture_code_select_html = """\
<select name="prefecture_code" id="id_prefecture_code">
<option value="">---------</option>
<option value="01">Hokkaido</option>
<option value="02">Aomori</option>
<option value="03">Iwate</option>
<option value="04">Miyagi</option>
<option value="05">Akita</option>
<option value="06">Yamagata</option>
<option value="07">Fukushima</option>
<option value="08">Ibaraki</option>
<option value="09">Tochigi</option>
<option value="10">Gunma</option>
<option value="11">Saitama</option>
<option value="12">Chiba</option>
<option value="13">Tokyo</option>
<option value="14" selected="selected">Kanagawa</option>
<option value="15">Niigata</option>
<option value="16">Toyama</option>
<option value="17">Ishikawa</option>
<option value="18">Fukui</option>
<option value="19">Yamanashi</option>
<option value="20">Nagano</option>
<option value="21">Gifu</option>
<option value="22">Shizuoka</option>
<option value="23">Aichi</option>
<option value="24">Mie</option>
<option value="25">Shiga</option>
<option value="26">Kyoto</option>
<option value="27">Osaka</option>
<option value="28">Hyogo</option>
<option value="29">Nara</option>
<option value="30">Wakayama</option>
<option value="31">Tottori</option>
<option value="32">Shimane</option>
<option value="33">Okayama</option>
<option value="34">Hiroshima</option>
<option value="35">Yamaguchi</option>
<option value="36">Tokushima</option>
<option value="37">Kagawa</option>
<option value="38">Ehime</option>
<option value="39">Kochi</option>
<option value="40">Fukuoka</option>
<option value="41">Saga</option>
<option value="42">Nagasaki</option>
<option value="43">Kumamoto</option>
<option value="44">Oita</option>
<option value="45">Miyazaki</option>
<option value="46">Kagoshima</option>
<option value="47">Okinawa</option>
</select>"""
        self.assertHTMLEqual(str(self.form['prefecture_code']), prefecture_code_select_html)

    def test_default_values(self):
        """Ensure default values are selected in unbound forms."""
        form = JPPlaceForm()
        self.assertIn('<option value="tokyo" selected>Tokyo</option>', str(form['prefecture_default']))
        self.assertIn('<option value="13" selected>Tokyo</option>', str(form['prefecture_code_default']))

    def test_JPPostalCodeField_formfield(self):
        self.assertIsInstance(JPPostalCodeField().formfield(), forms.JPPostalCodeField)
        self.assertHTMLEqual(
            str(self.form['postal_code']),
            '<input id="id_postal_code" maxlength="8" name="postal_code" type="text" value="251-0032" />',
        )

    def test_model_full_clean_valid(self):
        for postal_code in ('251-0032', '2510032'):
            with self.subTest(postal_code=postal_code):
                place = JPPlace(
                    prefecture='kagoshima',
                    prefecture_req='tokyo',
                    prefecture_code='46',
                    prefecture_code_req='13',
                    postal_code=postal_code,
                    postal_code_req=postal_code,
                    name='Test',
                )
                place.full_clean()

    def test_model_full_clean_invalid(self):
        for invalid_postal in ('2510-032', '251a0032', 'a51-0032', '25100321'):
            with self.subTest(postal_code=invalid_postal):
                place = JPPlace(
                    prefecture_req='tokyo',
                    prefecture_code_req='13',
                    postal_code_req=invalid_postal,
                    name='Test',
                )
                with self.assertRaises(ValidationError) as cm:
                    place.full_clean()
                self.assertIn(
                    'Enter a postal code in the format XXXXXXX or XXX-XXXX.',
                    cm.exception.message_dict['postal_code_req'],
                )

        invalid_prefecture_place = JPPlace(
            prefecture_req='invalid',
            prefecture_code_req='99',
            postal_code_req='2510032',
            name='Test',
        )
        with self.assertRaises(ValidationError) as cm:
            invalid_prefecture_place.full_clean()
        self.assertIn('prefecture_req', cm.exception.message_dict)
        self.assertIn('prefecture_code_req', cm.exception.message_dict)

    def test_model_field_deconstruct(self):
        _, _, _, pref_kwargs = JPPrefectureField().deconstruct()
        self.assertNotIn('choices', pref_kwargs)
        self.assertEqual(pref_kwargs['max_length'], 9)

        _, _, _, code_kwargs = JPPrefectureCodeField().deconstruct()
        self.assertNotIn('choices', code_kwargs)
        self.assertEqual(code_kwargs['max_length'], 2)

        postal_field = JPPostalCodeField(validators=())
        self.assertTrue(any(isinstance(v, JPPostalCodeValidator) for v in postal_field.validators))
        _, _, _, postal_kwargs = JPPostalCodeField().deconstruct()
        self.assertEqual(postal_kwargs['max_length'], 8)
        self.assertNotIn('validators', postal_kwargs)

    def test_JPPostalCodeValidator(self):
        validator = JPPostalCodeValidator()
        for valid in ('251-0032', '2510032'):
            with self.subTest(valid=valid):
                validator(valid)
        for invalid in ('2510-032', '251a0032', 'a51-0032', '25100321', '123456'):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValidationError) as cm:
                    validator(invalid)
                self.assertEqual(
                    cm.exception.messages,
                    ['Enter a postal code in the format XXXXXXX or XXX-XXXX.'],
                )
        serializer_factory(validator).serialize()

    def test_JPPrefectureSelect(self):
        f = forms.JPPrefectureSelect()
        out = '''<select name="prefecture">
<option value="hokkaido">Hokkaido</option>
<option value="aomori">Aomori</option>
<option value="iwate">Iwate</option>
<option value="miyagi">Miyagi</option>
<option value="akita">Akita</option>
<option value="yamagata">Yamagata</option>
<option value="fukushima">Fukushima</option>
<option value="ibaraki">Ibaraki</option>
<option value="tochigi">Tochigi</option>
<option value="gunma">Gunma</option>
<option value="saitama">Saitama</option>
<option value="chiba">Chiba</option>
<option value="tokyo">Tokyo</option>
<option value="kanagawa" selected="selected">Kanagawa</option>
<option value="niigata">Niigata</option>
<option value="toyama">Toyama</option>
<option value="ishikawa">Ishikawa</option>
<option value="fukui">Fukui</option>
<option value="yamanashi">Yamanashi</option>
<option value="nagano">Nagano</option>
<option value="gifu">Gifu</option>
<option value="shizuoka">Shizuoka</option>
<option value="aichi">Aichi</option>
<option value="mie">Mie</option>
<option value="shiga">Shiga</option>
<option value="kyoto">Kyoto</option>
<option value="osaka">Osaka</option>
<option value="hyogo">Hyogo</option>
<option value="nara">Nara</option>
<option value="wakayama">Wakayama</option>
<option value="tottori">Tottori</option>
<option value="shimane">Shimane</option>
<option value="okayama">Okayama</option>
<option value="hiroshima">Hiroshima</option>
<option value="yamaguchi">Yamaguchi</option>
<option value="tokushima">Tokushima</option>
<option value="kagawa">Kagawa</option>
<option value="ehime">Ehime</option>
<option value="kochi">Kochi</option>
<option value="fukuoka">Fukuoka</option>
<option value="saga">Saga</option>
<option value="nagasaki">Nagasaki</option>
<option value="kumamoto">Kumamoto</option>
<option value="oita">Oita</option>
<option value="miyazaki">Miyazaki</option>
<option value="kagoshima">Kagoshima</option>
<option value="okinawa">Okinawa</option>
</select>'''
        self.assertHTMLEqual(f.render('prefecture', 'kanagawa'), out)

    def test_JPPrefectureCodeSelect(self):
        f = forms.JPPrefectureCodeSelect()
        out = '''<select name="prefecture">
<option value="01">Hokkaido</option>
<option value="02">Aomori</option>
<option value="03">Iwate</option>
<option value="04">Miyagi</option>
<option value="05">Akita</option>
<option value="06">Yamagata</option>
<option value="07">Fukushima</option>
<option value="08">Ibaraki</option>
<option value="09">Tochigi</option>
<option value="10">Gunma</option>
<option value="11">Saitama</option>
<option value="12">Chiba</option>
<option value="13">Tokyo</option>
<option value="14" selected="selected">Kanagawa</option>
<option value="15">Niigata</option>
<option value="16">Toyama</option>
<option value="17">Ishikawa</option>
<option value="18">Fukui</option>
<option value="19">Yamanashi</option>
<option value="20">Nagano</option>
<option value="21">Gifu</option>
<option value="22">Shizuoka</option>
<option value="23">Aichi</option>
<option value="24">Mie</option>
<option value="25">Shiga</option>
<option value="26">Kyoto</option>
<option value="27">Osaka</option>
<option value="28">Hyogo</option>
<option value="29">Nara</option>
<option value="30">Wakayama</option>
<option value="31">Tottori</option>
<option value="32">Shimane</option>
<option value="33">Okayama</option>
<option value="34">Hiroshima</option>
<option value="35">Yamaguchi</option>
<option value="36">Tokushima</option>
<option value="37">Kagawa</option>
<option value="38">Ehime</option>
<option value="39">Kochi</option>
<option value="40">Fukuoka</option>
<option value="41">Saga</option>
<option value="42">Nagasaki</option>
<option value="43">Kumamoto</option>
<option value="44">Oita</option>
<option value="45">Miyazaki</option>
<option value="46">Kagoshima</option>
<option value="47">Okinawa</option>
</select>'''
        self.assertHTMLEqual(f.render('prefecture', '14'), out)

    def test_JPPostalCodeField(self):
        error_format = ['Enter a postal code in the format XXXXXXX or XXX-XXXX.']
        valid = {
            '251-0032': '2510032',
            '2510032': '2510032',
        }
        invalid = {
            '2510-032': error_format,
            '251a0032': error_format,
            'a51-0032': error_format,
            '25100321': error_format,
        }
        self.assertFieldOutput(forms.JPPostalCodeField, valid, invalid)
