#!/usr/bin/env python3
"""Комплексная проверка файловой системы и приложений."""

import os
import subprocess
from pathlib import Path
from datetime import datetime

# Основные пути для проверки всей системы
SYSTEM_ROOT = Path("C:/")
USER_HOME = Path("C:/Users/Пользователь")
LOCAL_APPDATA = USER_HOME / "AppData"

def get_disk_info():
    """Информация о диске."""
    try:
        result = subprocess.run(
            ["wmic", "logicaldisk", "get", "caption,freespace,capacity"],
            capture_output=True, text=True, timeout=30
        )
        return result.stdout.strip().split("\n")[:5]
    except Exception as e:
        return [f"Ошибка: {e}"]

def scan_directory(path, depth=2):
    """Сканирование директории."""
    if not path.exists():
        return {}
    
    files_list = list(path.rglob("*"))
    total_size = sum(f.stat().st_size for f in files_list if f.is_file())
    file_count = len([f for f in files_list if f.is_file()])
    dir_count = len([d for d in files_list if d.is_dir()])
    
    # Крупные файлы (>10MB)
    large_files = [
        {"name": f.name, "size_mb": round(f.stat().st_size/1024/1024, 2), 
         "path": str(f)} for f in files_list if f.is_file() and f.stat().st_size > 10*1024*1024
    ]
    
    return {
        "name": path.name,
        "path": str(path),
        "total_size_mb": round(total_size/1024/1024, 2),
        "file_count": file_count,
        "dir_count": dir_count,
        "large_files": large_files[:20]
    }

def get_installed_apps():
    """Список установленных приложений."""
    try:
        result = subprocess.run(
            ["wmic", "product", "get", "name,cversion,installlocation"],
            capture_output=True, text=True, timeout=60
        )
        lines = [line.strip() for line in result.stdout.split("\n") if line.strip()]
        return {"apps": lines, "count": len(lines)}
    except Exception as e:
        return {"apps": [str(e)], "count": 0}

def main():
    print("Запускается комплексная проверка...")
    
    # Сбор информации о диске
    disk_info = get_disk_info()
    
    # Сканирование основных директорий
    scan_targets = [
        Path("C:/Users/Пользователь"),  # Домашняя директория пользователя
        LOCAL_APPDATA,                   # AppData (конфигурация и кеш)
        USER_HOME / "Documents",          # Документы
        USER_HOME / "Pictures",           # Изображения
        USER_HOME / "Videos",             # Видео
        Path("C:/Program Files"),        # Установленные программы
    ]
    
    directories_stats = [scan_directory(target) for target in scan_targets]
    
    # Информация об установленных приложениях
    apps_info = get_installed_apps()
    
    # Генерация отчёта
    report_lines = [
        "# Комплексная проверка файловой системы и приложений\n",
        f"**Дата проверки:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n",
        "\n---\n"
    ]
    
    # Информация о диске
    report_lines.append("## Информация о диске\n")
    for line in disk_info:
        if line.strip():
            report_lines.append(f"{line}\n")
    
    # Статистика директорий
    report_lines.append("\n---\n\n## Статистика директорий\n\n")
    report_lines.append("| Директория | Размер (МБ) | Файлов | Папок |\n|------------|-------------|--------|-------|\n")
    
    for dir_stats in directories_stats:
        if dir_stats:
            total_size = dir_stats.get("total_size_mb", 0)
            file_count = dir_stats.get("file_count", 0)
            dir_count = dir_stats.get("dir_count", 0)
            
            report_lines.append(
                f"| **{dir_stats['name']}** | {total_size:.2f} | {file_count} | {dir_count} |\n"
            )
    
    # Ключевые файлы
    all_large_files = []
    for dir_stats in directories_stats:
        if dir_stats.get("large_files"):
            all_large_files.extend(dir_stats["large_files"])
    
    report_lines.append(f"\n---\n\n## Крупные файлы (более 10 МБ)\n\n")
    report_lines.append("**Всего найдено крупных файлов:** {}\n".format(len(all_large_files)))
    
    for i, f in enumerate(all_large_files[:30], 1):
        report_lines.append(f"{i}. **{f['name']}** ({f['size_mb']:.2f} МБ)\n")
        report_lines.append(f"   └─ `{f['path']}`\n\n")
    
    # Рекомендации по оптимизации
    total_size = sum(d.get("total_size_mb", 0) for d in directories_stats)
    
    report_lines.append("\n---\n\n## Рекомендации по оптимизации\n\n")
    report_lines.append("### 1. Очистка временных файлов\n")
    report_lines.append("""- Ежемесячная проверка и удаление старых временных файлов (*.tmp, *.log)
- Анализ кеша браузеров (Google Chrome, Opera GX)
- Очистка корзины системных утилит
""")
    
    report_lines.append("\n### 2. Оптимизация производительности\n")
    report_lines.append("""- Регулярное обновление приложений и драйверов
- Мониторинг свободного места на диске (рекомендуется >15%)
- Дефрагментация диска при необходимости
""")
    
    report_lines.append("\n### 3. Резервное копирование\n")
    report_lines.append("""- Автоматическое бэкапирование важных данных (еженедельно)
- Синхронизация с облачными хранилищами (OneDrive, Google Drive)
- Создание точек восстановления системы
""")
    
    report_lines.append("\n### 4. Мониторинг установленных приложений\n")
    app_count = apps_info.get("count", 0)
    report_lines.append(f"- Обнаружено приложений: {app_count}\n")
    report_lines.append("- Регулярный анализ использования ресурсов (CPU, память, диск)\n- Оптимизация запуска необходимых программ при старте системы\n")
    
    # Итоговая сводка
    report_lines.append("\n---\n\n## Итоговая сводка\n\n")
    total_files = sum(d.get("file_count", 0) for d in directories_stats)
    report_lines.append(f"**Общий объём данных:** {total_size:.2f} МБ\n")
    report_lines.append(f"**Суммарное количество файлов:** {total_files}\n")
    report_lines.append(f"**Количество папок:** {sum(d.get('dir_count', 0) for d in directories_stats)}\n")
    
    # Сохранение отчёта
    output_file = LOCAL_APPDATA / "System" / "comprehensive_check_report.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("".join(report_lines))
    
    print(f"\nОтчёт сохранён: {output_file}")
    
    return {
        "status": "success",
        "directories_checked": len(directories_stats),
        "total_size_mb": round(total_size, 2),
        "total_files": total_files,
        "applications_count": app_count,
        "report_path": str(output_file)
    }

if __name__ == "__main__":
    result = main()
    print("\n" + "="*60)
    print("Сводка результатов:")
    for key, value in result.items():
        if isinstance(value, (int, float)):
            print(f"- {key}: {value}")
    print("="*60)
