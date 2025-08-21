# 🎧 Streaming Service Analytics — Pet Project

Проект имитирует аналитику стримингового сервиса (по мотивам Звука/Spotify): метрики удержания, воронки прослушиваний и A/B-тест фич рекомендаций. Есть отдельный срез для **детского раздела**.

## Цели
- EDA событий прослушивания.
- Метрики: DAU/MAU, completion/skip, retention.
- Когорты (эскиз), сравнение Kids vs Non-kids.
- A/B-тест: новая лента рекомендаций (uplift completion rate).
- Streamlit-дашборд для исследования данных.

## Данные
`synth` датасет за июль 2025:
- `user_id`, `timestamp`, `event` (`play_start`, `play_complete`, `skip`, `like`, `add_to_playlist`),
- `track_id`, `artist_id`, `genre`, `platform`, `is_kids`, `ab_group`.

## Запуск дашборда
```bash
cd dashboard
pip install -r ../requirements.txt
streamlit run app.py
```

## Структура
```
streaming-analytics-petproject/
├─ data/events.csv
├─ sql/queries.sql
├─ notebooks/
│  ├─ eda.ipynb
│  ├─ metrics.ipynb
│  └─ ab_test.ipynb
├─ dashboard/app.py
├─ requirements.txt
└─ README.md
```

## Примечание
Данные синтетические и не отражают реальное поведение пользователей.