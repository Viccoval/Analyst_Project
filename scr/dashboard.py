import os
import sys
import streamlit as st

# Добавляем корень проекта в sys.path, чтобы Python видел пакет scr
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# Импортируем функции из analyzer.py
from scr.analyzer import load_data, preprocess_data, count_by_date, count_by_hour

def main():
    st.title("📊 Habr News Dashboard")

    # Путь к CSV-файлу
    data_path = os.path.join(BASE_DIR, 'data', 'habr_news.csv')

    # Проверка существования файла
    if not os.path.exists(data_path):
        st.error(f"Файл с данными не найден: {data_path}")
        return

    # Загружаем и обрабатываем данные
    df = load_data(data_path)
    df = preprocess_data(df)

    # Выводим таблицу
    st.subheader("Таблица новостей")
    st.dataframe(df)

    # Визуализация по датам
    st.subheader("Анализ по датам")
    st.line_chart(count_by_date(df))

    # Визуализация по часам
    st.subheader("Анализ по часам")
    st.bar_chart(count_by_hour(df))

if __name__ == "__main__":
    main()