#!/usr/bin/env python3
"""
Сбор и очистка кеша и временных файлов мобильного устройства.
Анализ хранилища, оптимизация производительности.
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import json

# Основные пути для анализа
HERMES_HOME = Path(os.getenv('LOCALAPPDATA', r'C:\Users\Пользователь\AppData\Local'))
SCRATCH_DIR = HERMES_HOME / 'cache' / 'scratch'
TEMP_DIRS = [
    HERMES_HOME / 'hermes',
    HERMES_HOME / 'cron',
    HERMES_HOME / 'cache',
]

def get_directory_size(path: Path) -> float:
    """Получить размер директории в МБ."""
    total_size = 0
    for dirpath, _, filenames in os.walk(path):
        for filename in filenames:
            filepath = Path(dirpath) / filename
            try:
                total_size += filepath.stat().st_size
            except (FileNotFoundError, PermissionError):
                pass
    return round(total_size / (1024 * 1024), 2)

def count_files(path: Path) -> tuple:
    """Подсчитать количество файлов и поддиректорий."""
    file_count = sum(1 for _ in path.rglob('*') if _.is_file())
    dir_count = sum(1 for _ in path.rglob('*') if _.is_dir())
    return file_count, dir_count

def find_temp_files(path: Path) -> list:
    """Найти временные файлы (кеш, логи)."""
    temp_patterns = ['.log', '.tmp', '.cache', '.bak']
    temp_files = []
    
    for dirpath, _, filenames in os.walk(path):
        for filename in filenames:
            if any(pattern in filename.lower() for pattern in temp_patterns) or \
               filename.startswith('.'):
                filepath = Path(dirpath) / filename
                try:
                    stat = filepath.stat()
                    temp_files.append({
                        'name': filename,
                        'path': str(filepath),
                        'size_mb': round(stat.st_size / (1024 * 1024), 3),
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d')
                    })
                except Exception:
                    pass
    
    return sorted(temp_files, key=lambda x: x['size_mb'], reverse=True)

def calculate_cleanup_metrics() -> dict:
    """Рассчитать метрики для очистки."""
    metrics = {}
    
    for temp_dir in TEMP_DIRS:
        if temp_dir.exists():
            file_count, dir_count = count_files(temp_dir)
            size_mb = get_directory_size(temp_dir)
            
            metrics[str(temp_dir)] = {
                'files': file_count,
                'directories': dir_count,
                'size_mb': size_mb,
                'temp_files': find_temp_files(temp_dir)[:20]  # Топ-20 файлов
            }
    
    return metrics

def generate_cleanup_report(metrics: dict) -> str:
    """Сгенерировать отчёт по очистке."""
    report = []
    report.append("# 🧹 Отчёт по кешу и временным файлам\n")
    report.append(f"**Дата проверки:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    total_size = sum(d['size_mb'] for d in metrics.values())
    total_files = sum(d['files'] for d in metrics.values())
    
    report.append(f"## 📊 Общая статистика\n")
    report.append(f"- **Всего директорий:** {len(metrics)}\n")
    report.append(f"- **Общий объём данных:** {total_size:.2f} МБ\n")
    report.append(f"- **Суммарное количество файлов:** {total_files}\n")
    
    for path, data in metrics.items():
        report.append(f"\n## 📁 {Path(path).name}\n")
        report.append(f"**Путь:** `{path}`\n")
        report.append(f"- **Размер:** {data['size_mb']:.2f} МБ\n")
        report.append(f"- **Файлов:** {data['files']}\n")
        report.append(f"- **Директорий:** {data['directories']}\n")
        
        if data['temp_files']:
            report.append("\n**Топ временных файлов:**\n")
            for i, f in enumerate(data['temp_files'][:10], 1):
                report.append(f"{i}. **{f['name']}** ({f['size_mb']:.3f} МБ) - {f['modified']}\n   └─ `{f['path']}`\n")
    
    return '\n'.join(report)

def main():
    """Основная функция сбора и анализа."""
    print("🧹 Начало сбора кеша и временных файлов...")
    
    metrics = calculate_cleanup_metrics()
    report = generate_cleanup_report(metrics)
    
    # Сохранение отчёта
    output_file = HERMES_HOME / 'cache' / 'cleanup_report.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ Отчёт сохранён: {output_file}")
    
    # Подсчитаем статистику
    total_size = sum(d['size_mb'] for d in metrics.values())
    total_files = sum(d['files'] for d in metrics.values())
    
    return json.dumps({
        'status': 'success',
        'total_directories': len(metrics),
        'total_size_mb': round(total_size, 2),
        'total_files': total_files,
        'report_path': str(output_file)
    }, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    result = main()
    print("\n" + "="*60)
    print(result)
    print("="*60)
