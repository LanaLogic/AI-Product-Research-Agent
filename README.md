# Агент продуктового анализа на LangChain

Легкий демо-проект с агентом для анализа продуктовых идей.

Точки входа:
- `main.py` — версия с OpenAI
- `main_ollama.py` — версия с локальной моделью Ollama

Инструменты агента:
- `calculator` — безопасные математические расчеты
- `tavily_search` — веб-поиск по рынку, трендам и конкурентам
- `save_note` — сохранение итогов в `agent_notes.txt`

## Быстрый старт (5 команд)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python main.py
```

После команды `copy` откройте `.env` и добавьте ключи:

```env
OPENAI_API_KEY=...
TAVILY_API_KEY=...
```

## Полная установка

1. Создайте и активируйте виртуальное окружение:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Создайте `.env` из шаблона:

```powershell
copy .env.example .env
```

4. Добавьте API-ключи в `.env`.

## Запуск

### OpenAI

```bash
python main.py
```

### Ollama

1. Установите Ollama (если еще не установлен).
2. Скачайте модель:

```bash
ollama pull qwen3.5:2b
```

3. Запустите скрипт:

```bash
python main_ollama.py
```

## Настройки и отладка

- `TRACE_ENABLED = True` в `main.py` и `main_ollama.py` включает пошаговую трассировку.
- `recursion_limit` ограничивает число шагов агента и защищает от зацикливания.
- Заметки сохраняются в `agent_notes.txt`.

## Безопасность для публичного репозитория

- Никогда не коммитьте `.env` с реальными ключами.
- Публикуйте только `.env.example`.
- При случайной утечке ключей сразу выполните ротацию ключей в OpenAI/Tavily.
