#!/bin/bash
echo "🚀 Инициализация структуры week1..."
mkdir -p src data reports
touch src/main.py src/generator.py src/inspector.py reports/.gitkeep data/.gitkeep
chmod +x src/*.py
echo "✅ Готово. Проверь: ls -la"
