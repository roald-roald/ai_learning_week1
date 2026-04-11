import csv
import random
import os

def generate_csv(filepath: str, rows: int = 100) -> None:
    """Генерирует тестовые банковские данные."""
    # Создаём папку, если нет
    os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        # Заголовки
        writer.writerow(['age', 'income', 'credit_score', 'is_churned'])
        
        # Генерация строк
        for _ in range(rows):
            writer.writerow([
                random.randint(18, 65),                    # возраст 18-65
                round(random.gauss(85000, 25000), 2),      # доход ~ нормальное распределение
                random.randint(300, 850),                  # кредитный рейтинг
                random.choice([0, 0, 0, 0, 1])             # отток: 20% клиентов
            ])
    
    print(f"✅ Сгенерировано {rows} строк → {filepath}")

if __name__ == '__main__':
    generate_csv('data/mock_bank_data.csv')
