# telegramanalyzer

Набор Python-скриптов для анализа Telegram-экспорта:
- фильтрация сообщений конкретного автора;
- подсчёт самых частых слов;
- разделение слов на русский/английский;
- группировка слов по рифмам для RU и EN.

## Что это за проект

Это последовательный офлайн-пайплайн. Скрипты читают JSON-экспорт Telegram, строят словарь частот и формируют рифмовые группы.

## Структура

- `jsoncleaner.py` - фильтрация сообщений по имени автора.
- `countwords.py` - подсчёт частот слов.
- `divideruanden.py` - разделение слов на RU/EN.
- `ru_rhyme_grouper.py` - рифмы для русских слов (`ruaccent`).
- `en_rhyme_grouper.py` - рифмы для английских слов (`pronouncing`).
- `data/input/` - входные данные (локально, не коммитятся).
- `data/output/` - результаты (локально, не коммитятся).

## Требования

- Python 3.10+ (рекомендуется)
- Пакеты:
  - `ruaccent`
  - `pronouncing`

Установка:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install ruaccent pronouncing
```

## Входы и выходы

- Положите Telegram JSON-экспорт в `data/input/result.json`.
- Все результаты пайплайна пишутся в `data/output/`.

## Как запустить

1. Положите экспорт в `data/input/result.json`.
2. Выполните скрипты по порядку:

```bash
python jsoncleaner.py --author "Ванчо"
python countwords.py
python divideruanden.py
python ru_rhyme_grouper.py
python en_rhyme_grouper.py
```

По умолчанию используются пути:
- `data/input/result.json`
- `data/output/...`

Все скрипты принимают CLI-аргументы (`--input`, `--output` и т.д.), при необходимости запустите `python <script>.py --help`.

## Безопасная публикация на GitHub

- В репозитории уже есть `.gitignore`, который исключает:
  - локальные входные и выходные данные в `data/input/` и `data/output/`;
  - legacy-артефакты (`result.json`, `output_vancho_messages.json` и т.д.);
  - служебные файлы Python.
- Перед первым `git push` проверьте, что в индекс попали только код и документация:

```bash
git status
git add .
git status
```

Подробный список дальнейших улучшений: `TODO.md`.
