# Цели
.PHONY: format lint test typecheck all

# Директория с исходным кодом
args ?=
SRC_DIR = bot
ALL_DIR = bot tests
UV_RUN = uv run

# Форматирование кода
format: isort-format ruff-format

# Линтинг кода
lint: isort-check ruff-lint

# Тестирование
test:
	$(UV_RUN) pytest --cov=bot --cov-report=term-missing $(args)


# Линтинг кода
ruff-lint:
	$(UV_RUN) ruff check $(ALL_DIR)

# Проверка импортов (без изменения файлов)
isort-check:
	$(UV_RUN) isort --check-only --diff $(ALL_DIR)

# Форматирование импортов
isort-format:
	$(UV_RUN) isort $(ALL_DIR)

# Форматирование кода с помощью ruff
ruff-format:
	$(UV_RUN) ruff format $(ALL_DIR)
	$(UV_RUN) ruff check $(ALL_DIR) --fix

# Проверка типов
typecheck:
	$(UV_RUN) mypy --show-error-codes $(SRC_DIR)

# Полная проверка
all: format lint typecheck test

