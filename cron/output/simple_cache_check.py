#!/usr/bin/env python3
"""Лёгкий сбор кеша мобильного устройства."""

import os
from pathlib import Path
from datetime import datetime

# Пути
BASE = Path(r'C:\Users\Пользователь\AppData\Local')
HERMES = BASE / 'hermes'
CRON = BASE / 'cron'
CACHE = BASE / 'cache'

def get_stats(path: Path) -> dict:
    """Статистика директории."""
    if not path.exists():
        return {}
    
    total_size = sum(f.stat().st_size for f in path.rglob('*') if f.is_file())
    files = len(list(path.rglob('*')))
    
    return {
        'name': path.name,
        'path': str(path),
        'size_mb': round(total_size / 1024 / 1024, 2),
        'file_count': files,
        'date': datetime.now().strftime('%Y-%m-%d')
    }

def main():
    print("🧹 Сбор кеша мобильного устройства...")
    
    results = [get_stats(HERMES), get_stats(CRON), get_stats(CACHE)]
    
    report = f"""# 📱 Отчёт по кешу и временным файлам

**Дата:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Статистика

| Директория | Размер (МБ) | Файлов |
|------------|-------------|--------|
"""
    
    for r in results:
        report += f"| **{r['name']}** | {r['size_mb']:.2f} | {r['file_count']} |\n"
    
    total_size = sum(r['size_mb'] for r in results)
    report += f"\n## Итого\n- **Общий объём:** {total_size:.2f} МБ\n"
    
    output_file = BASE / 'cache' / 'cleanup_report.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ Отчёт сохранён: {output_file}")

if __name__ == '__main__':
    main()
