# Mini ETL with Pandas

Небольшой ETL-проект на Python и Pandas для обработки данных интернет-магазина Olist.

## Используемые технологии

- Python 3
- Pandas
- Logging

## Структура проекта

```
mini_etl/
│
├── data/              # Исходные CSV-файлы
├── output/            # Результат работы ETL
├── logs/              # Логи выполнения
├── etl.py             # Основной ETL-скрипт
├── requirements.txt
├── .gitignore
└── README.md
```

## Что делает ETL

1. Загружает данные из CSV-файлов.
2. Выполняет очистку данных:
   - удаляет дубликаты;
   - преобразует даты в формат `datetime`;
   - приводит названия городов к нижнему регистру;
   - удаляет лишние пробелы;
   - проверяет наличие отрицательных значений.
3. Строит аналитические таблицы:
   - `fact_orders`
   - `dim_customers`
4. Сохраняет результат в папку `output`.
5. Записывает этапы выполнения в лог-файл.

## Как запустить

Установить зависимости:

```bash
pip install -r requirements.txt
```

Запустить ETL:

```bash
python etl.py
```

После выполнения будут созданы:

- `output/fact_orders.csv`
- `output/dim_customers.csv`
- `logs/etl.log`

## Используемый датасет

Olist Brazilian E-commerce Dataset.
