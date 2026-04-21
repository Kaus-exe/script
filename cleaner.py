import pandas as pd
import os

files = ['students.csv', 'employees.json', 'sales.txt', 'products.xlsx - Sheet1.csv']

for file_name in files:
    if os.path.exists(file_name):
        print(f"Начинаю чистить: {file_name}")

        if file_name.endswith('.csv'):
            df = pd.read_csv(file_name)
        elif file_name.endswith('.json'):
            df = pd.read_json(file_name)
        elif file_name.endswith('.txt'):
            df = pd.read_csv(file_name, sep='\t')

        df = df.drop_duplicates()
        df = df.fillna("Нет данных")

        new_name = "READY_" + file_name.replace('.csv', '').replace('.json', '').replace('.txt', '') + ".csv"
        df.to_csv(new_name, index=False, encoding='utf-8-sig')
        print(f" Файл: {new_name}")
    else:
        print(f" Файл {file_name} не найден ")