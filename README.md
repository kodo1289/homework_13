# homework_13

Проверка тегов проекта с помощью unittest и GitHub Actions.

## Требования к `normalize_tag(text)`
- вход: строка;
- удаляются только пробельные символы по краям (внутренние пробелы не меняются);
- результат приводится к нижнему регистру;
- если после удаления пробелов строка пуста — `ValueError`.

## Команда проверки
```
python -m unittest discover -s tests -v
```
(на Windows локально: `py -3.12 -m unittest discover -s tests -v`)
