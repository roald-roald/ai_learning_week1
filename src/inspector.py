import csv
import os
import statistics

def inspect_csv(filepath: str, output_path: str = 'reports/summary.txt') -> None:
    """Анализирует CSV-файл и сохраняет отчёт."""
    
    # Читаем данные
    with open(filepath, 'r', newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    if not rows:
        print("⚠️ Файл пуст")
        return
    
    # Базовая статистика
    n_rows = len(rows)
    n_cols = len(rows[0].keys())
    
    # Числовые колонки для анализа
    numeric_cols = ['age', 'income', 'credit_score']
    stats = {}
    for col in numeric_cols:
        values = [float(row[col]) for row in rows if row[col].strip()]
        if values:
            stats[col] = {
                'mean': round(statistics.mean(values), 2),
                'median': round(statistics.median(values), 2),
                'min': min(values),
                'max': max(values)
            }
    
    # Анализ целевой переменной
    churn_counts = {'0': 0, '1': 0}
    for row in rows:
        val = row.get('is_churned', '').strip()
        if val in churn_counts:
            churn_counts[val] += 1
    
    # Формируем отчёт
    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write(f"📊 Отчёт по {filepath}\n")
        out.write(f"Строк: {n_rows}, Столбцов: {n_cols}\n\n")
        out.write("📈 Числовые колонки:\n")
        for col, s in stats.items():
            out.write(f"  {col}: mean={s['mean']}, median={s['median']}, range=[{s['min']}, {s['max']}]\n")
        out.write(f"\n🎯 Распределение is_churned:\n")
        for label, count in churn_counts.items():
            pct = count / n_rows * 100
            out.write(f"  {label}: {count} ({pct:.1f}%)\n")
    
    print(f"✅ Отчёт сохранён в {output_path}")

if __name__ == '__main__':
    inspect_csv('data/mock_bank_data.csv')
