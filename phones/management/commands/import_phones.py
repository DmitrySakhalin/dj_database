import csv
from django.core.management.base import BaseCommand
from phones.models import Phone

class Command(BaseCommand):
    help = 'Импорт телефонов из CSV файла в модель Phone'

    def handle(self, *args, **options):
        with open('phones.csv', 'r', encoding='utf-8') as csvfile:
            phone_reader = csv.reader(csvfile, delimiter=';')
            next(phone_reader)

            for line in phone_reader:
                if not line or len(line) < 6:
                    continue
                _, name, image, price, release_date, lte_exists = line[:6]
                Phone.objects.create(
                    name=name.strip(),
                    image=image.strip(),
                    price=price.strip(),
                    release_date=release_date.strip(),
                    lte_exists=lte_exists.strip().lower() in ('true', '1', 'да', '+'),
                )
        self.stdout.write(self.style.SUCCESS('Phones imported successfully!'))
