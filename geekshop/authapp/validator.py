from django.core.exceptions import ValidationError
from django.utils.translation import ugettext_lazy as _


def validate_name(value):
    if value.isdigit():
        raise ValidationError(
            _(f'Имя не может быть только цифрами'),
            params={'value': value},
        )
    if not value.isalpha():
        raise ValidationError(
            _(f'Имя не может содержать цифры'),
            params={'value': value},
        )


def validate_first_name_length(value):
    if len(value) < 6:
        raise ValidationError(
            _(f'Длина поля "Фамилии" не должно быть меньше 6 символов'),
            params={'value': value}
        )


def validate_last_name_length(value):
    if len(value) < 6:
        raise ValidationError(
            _(f'Длина поля "Именя пользователя" не должно быть меньше 6 символов'),
            params={'value': value}
        )
