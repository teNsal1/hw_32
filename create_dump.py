import json
import django
from django.core import serializers

# Настройка Django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'barbershop.settings')
django.setup()

# Импортируем модели (без CustomUser)
from core.models import Service, Master, Review, Order

# Сериализуем данные
data = serializers.serialize('json', [
    *Service.objects.all(),
    *Master.objects.all(),
    *Review.objects.all(),
    *Order.objects.all(),
], use_natural_foreign_keys=True, use_natural_primary_keys=True)

# Записываем в файл с поддержкой кириллицы
parsed = json.loads(data)
with open('dump.json', 'w', encoding='utf-8') as f:
    json.dump(parsed, f, ensure_ascii=False, indent=4)

print("✅ Дамп базы данных сохранён в dump.json с поддержкой кириллицы!")