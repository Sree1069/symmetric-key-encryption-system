from django import forms

ALGORITHM_CHOICES = [
    ('aes', 'AES'),
    ('des', 'DES'),
    ('tdes', 'Triple DES'),
    ('blowfish', 'Blowfish'),
    ('twofish', 'Twofish'),
    ('rc6', 'RC6'),
    ('serpent', 'Serpent'),
    ('mars', 'MARS'),
]

class EncryptionForm(forms.Form):
    text = forms.CharField(widget=forms.Textarea)
    key = forms.CharField(max_length=100)
    algorithm = forms.ChoiceField(choices=ALGORITHM_CHOICES)
    action = forms.ChoiceField(choices=[('encrypt','Encrypt'),('decrypt','Decrypt')])