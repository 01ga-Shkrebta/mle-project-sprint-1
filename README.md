# Проект по оценке стоимости недвижимости

# Проект по оценке стоимости недвижимости

## Структура проекта

### Часть 1 (Airflow)
- DAG: part1_airflow/dags/
  - prepare_churn_dataset — основной ETL-пайплайн
  - clean_churn_dataset — пайплайн очистки данных
  - alt_churn — альтернативный DAG с контекстным менеджером

- Плагины: part1_airflow/plugins/
- Ноутбуки: part1_airflow/notebooks/

### Часть 2 (DVC)
- Скрипты: part2_dvc/scripts/
  - data.py — получение данных
  - fit.py — обучение модели
  - evaluate.py — оценка качества

- Конфигурация DVC:
  - part2_dvc/dvc.yaml
  - part2_dvc/params.yaml
  - part2_dvc/dvc.lock

- Артефакты:
  - Данные: part2_dvc/data/
  - Модели: part2_dvc/models/
  - Метрики: part2_dvc/cv_results/

## Данные и модель
- Очищенные данные: таблица clean_users_churn в базе данных.
- Модель: сохранена в S3, бакет s3-student-mle-20260624-4fe40d5155-freetrack

## Как воспроизвести
1. Настрой Airflow на ВМ.
2. Запусти DAG prepare_churn_dataset и clean_churn_dataset.
3. Для DVC-пайплайна выполни:
   cd part2_dvc
   dvc repro

