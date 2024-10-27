from django.db import models


class CoreModel(models.Model):
    """
    Абстрактная модель.
    Добавляет флаг is_published.
    Добавляет поле created_at.
    """

    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.')
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        abstract = True
