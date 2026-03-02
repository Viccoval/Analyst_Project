import pandas as pd


def load_data(filepath):
    """
    Загружает CSV файл в DataFrame.
    """
    return pd.read_csv(filepath)


def preprocess_data(df):
    """
    Предобрабатывает данные:
    - Преобразует дату публикации
    - Добавляет колонку с датой без времени
    """
    df["published_at"] = pd.to_datetime(df["published_at"])
    df["date"] = df["published_at"].dt.date
    df["hour"] = df["published_at"].dt.hour
    return df


def count_by_date(df):
    """
    Группирует статьи по дате публикации.
    """
    return df.groupby("date").size().reset_index(name="count")


def count_by_hour(df):
    """
    Группирует статьи по часу публикации.
    """
    return df.groupby("hour").size().reset_index(name="count")