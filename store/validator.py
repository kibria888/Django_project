from django.core.exceptions import ValidationError

def max_size_validator(file):
    size_in_kb = 100
    if file.size > size_in_kb:
        raise ValidationError(f'Files cannot be larger than {size_in_kb} kb')