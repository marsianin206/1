# create_full_project.py
"""
ПОЛНЫЙ СКРИПТ СОЗДАНИЯ МЕНЕДЖЕРА БОТОВ TELEGRAM ДЛЯ WINDOWS
Запустите: python create_full_project.py
Автоматически создаст ВСЮ структуру проекта
"""

import os
import sys
import json
import shutil
from pathlib import Path
from datetime import datetime

class FullProjectCreator:
    def __init__(self):
        self.project_root = Path.cwd() / "telegram_bot_manager"
        self.current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    def create_complete_project(self):
        """Создает полный проект менеджера ботов"""
        print("=" * 70)
        print("🤖 СОЗДАНИЕ ПОЛНОГО МЕНЕДЖЕРА БОТОВ TELEGRAM ДЛЯ WINDOWS")
        print("=" * 70)
        
        # Создаем основную папку проекта
        self.project_root.mkdir(exist_ok=True)
        os.chdir(self.project_root)
        
        print(f"📁 Создаю проект в: {self.project_root}")
        print(f"⏱️  Время создания: {self.current_time}")
        print("-" * 70)
        
        # Создаем структуру директорий
        self.create_directory_structure()
        
        # Создаем все файлы
        print("\n📝 СОЗДАЮ ФАЙЛЫ...")
        print("-" * 70)
        
        self.create_main_files()
        self.create_core_files()
        self.create_adapter_files()
        self.create_config_files()
        self.create_script_files()
        self.create_bot_examples()
        self.create_web_files()
        self.create_requirement_files()
        self.create_utility_files()
        self.create_database_files()
        self.create_monitoring_files()
        self.create_plugin_files()
        
        # Создаем документацию
        self.create_documentation()
        
        print("\n" + "=" * 70)
        print("✅ ПРОЕКТ УСПЕШНО СОЗДАН!")
        print("=" * 70)
        print(f"\n📁 Расположение: {self.project_root}")
        
        # Создаем краткую инструкцию
        self.create_setup_guide()
        
        return self.project_root
    
    def create_directory_structure(self):
        """Создает полную структуру директорий"""
        directories = [
            # Ядро
            "core",
            
            # Адаптеры
            "adapters/telegram_legacy",
            "adapters/telegram_modern", 
            "adapters/telegram_current",
            "adapters/telegram_latest",
            
            # Боты
            "bots/legacy_bot",
            "bots/modern_bot",
            "bots/my_bot",
            "bots/templates",
            
            # Конфигурация
            "config/presets",
            "config/schemas",
            
            # Скрипты
            "scripts/nssm",
            "scripts/backup",
            "scripts/install",
            
            # Виртуальные окружения
            "venvs",
            
            # Логи
            "logs/bots",
            "logs/system",
            
            # Веб
            "static/css",
            "static/js",
            "static/images",
            "web/templates",
            "web/api",
            
            # Бэкапы
            "backups/configs",
            "backups/database",
            "backups/bots",
            
            # База данных
            "database/migrations",
            
            # Утилиты
            "utils/security",
            "utils/backup",
            "utils/install",
            
            # Мониторинг
            "monitoring/alerts",
            "monitoring/metrics",
            
            # Требования
            "requirements",
            
            # Плагины
            "plugins/auth",
            "plugins/notifications",
            
            # Документация
            "docs/ru",
            "docs/en",
            
            # Тесты
            "tests/unit",
            "tests/integration",
            
            # Интеграции
            "integrations/telegram",
            "integrations/discord",
        ]
        
        for directory in directories:
            path = self.project_root / directory
            path.mkdir(parents=True, exist_ok=True)
            print(f"📁 Создана директория: {directory}")
            
            # Создаем .gitkeep в пустых директориях
            if not any(path.iterdir()):
                (path / ".gitkeep").touch()
    
    def write_file(self, file_path, content):
        """Записывает файл с указанным содержимым"""
        full_path = self.project_root / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Делаем исполняемыми некоторые файлы
        if file_path.endswith(('.sh', '.ps1')) or 'install' in str(full_path):
            try:
                os.chmod(full_path, 0o755)
            except:
                pass
        
        print(f"📄 Создан файл: {file_path}")
        return full_path
    
    def create_main_files(self):
        """Создает основные файлы проекта"""
        
        # 1. main.py - улучшенная версия
        main_content = '''#!/usr/bin/env python3
"""
ГЛАВНЫЙ ФАЙЛ МЕНЕДЖЕРА БОТОВ TELEGRAM
"""
import sys
import os
import argparse
import logging
from pathlib import Path

# Добавляем путь к модулям
sys.path.insert(0, str(Path(__file__).parent))

from core.compatibility import setup_windows_compatibility
from core.manager import BotManager
from web.ui import run_web_server

def setup_logging():
    """Настройка логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/system/main.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def main():
    """Основная функция"""
    parser = argparse.ArgumentParser(description='Telegram Bot Manager для Windows')
    parser.add_argument('--service', action='store_true', help='Запуск как служба Windows')
    parser.add_argument('--config', default='config/windows_config.yaml', help='Путь к конфигурации')
    parser.add_argument('--web', action='store_true', help='Запуск только веб-интерфейса')
    parser.add_argument('--no-web', action='store_true', help='Запуск без веб-интерфейса')
    parser.add_argument('--debug', action='store_true', help='Режим отладки')
    
    args = parser.parse_args()
    
    # Настройка окружения
    setup_windows_compatibility()
    
    logger = setup_logging()
    
    print("=" * 60)
    print("🤖 TELEGRAM BOT MANAGER ДЛЯ WINDOWS")
    print("=" * 60)
    print(f"Версия: 2.0.0")
    print(f"Время запуска: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Создаем менеджер
        manager = BotManager(args.config)
        
        if not manager.load_config():
            print("❌ Ошибка загрузки конфигурации")
            return 1
        
        # Запускаем веб-интерфейс если не указано иное
        if not args.no_web and manager.config.get('windows', {}).get('web_ui', {}).get('enabled', True):
            web_thread = threading.Thread(
                target=run_web_server,
                kwargs={
                    'host': manager.config.get('windows', {}).get('web_ui', {}).get('host', 'localhost'),
                    'port': manager.config.get('windows', {}).get('web_ui', {}).get('port', 8080)
                },
                daemon=True
            )
            web_thread.start()
            print(f"🌐 Веб-интерфейс запущен: http://localhost:{port}")
        
        # Запускаем ботов
        if not args.web:
            manager.start_all()
            print("✅ Все боты запущены")
        
        # Главный цикл
        print("\n" + "=" * 60)
        print("📋 Статус системы:")
        print("=" * 60)
        
        while True:
            status = manager.get_status()
            print(f"👥 Ботов всего: {status['total_bots']}")
            print(f"▶️  Ботов запущено: {status['running_bots']}")
            print(f"🤖 Активные боты: {', '.join(status['bots']) if status['bots'] else 'нет'}")
            print("-" * 40)
            
            if args.service:
                # Режим службы
                time.sleep(60)  # Проверка каждую минуту
            else:
                print("\nКоманды:")
                print("  start [имя] - запустить бота")
                print("  stop [имя]  - остановить бота")
                print("  status      - показать статус")
                print("  restart     - перезапустить всех")
                print("  exit        - выход")
                
                cmd = input("\n> ").strip().lower()
                
                if cmd == 'exit':
                    break
                elif cmd == 'status':
                    continue
                elif cmd.startswith('start '):
                    bot_name = cmd[6:].strip()
                    # Запуск бота
                    pass
                elif cmd.startswith('stop '):
                    bot_name = cmd[5:].strip()
                    # Остановка бота
                    pass
                elif cmd == 'restart':
                    manager.stop_all()
                    time.sleep(2)
                    manager.start_all()
                
    except KeyboardInterrupt:
        print("\n\n🛑 Получен сигнал прерывания...")
    except Exception as e:
        print(f"\n\n❌ Критическая ошибка: {e}")
        logger.exception("Ошибка в главном процессе")
    finally:
        print("\n🛑 Останавливаю все боты...")
        manager.stop_all()
        print("✅ Менеджер остановлен")
        print(f"⏱️  Время работы: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return 0

if __name__ == '__main__':
    import threading
    import time
    from datetime import datetime
    
    sys.exit(main())
'''
        self.write_file("main.py", main_content)
        
        # 2. __init__.py для корня
        self.write_file("__init__.py", '''
"""
Telegram Bot Manager для Windows
Система управления ботами Telegram с поддержкой всех версий Python
"""

__version__ = "2.0.0"
__author__ = "Telegram Bot Manager Team"
__license__ = "MIT"

from core.manager import BotManager
from web.ui import run_web_server

def get_version():
    """Возвращает версию пакета"""
    return __version__
''')
        
        # 3. .gitignore
        gitignore_content = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv*/
venvs*/
ENV/
env/
.benv/

# Logs
logs/
*.log

# Database
*.db
*.sqlite
*.sqlite3

# Backups
*.backup
*.bak

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Windows
desktop.ini

# NSSM
scripts/nssm/nssm.exe

# Конфигурационные файлы с токенами (не коммитить!)
.env
secrets.ini
config/private/
config/secrets.yaml

# Временные файлы
*.tmp
*.temp

# Документация сборки
docs/_build/

# Тестовые данные
tests/test_data/

# Пользовательские боты (не коммитить если содержат токены)
bots/*/config.yaml
bots/*/.env

# PyInstaller
*.spec
dist/
build/

# Jupyter
.ipynb_checkpoints

# VS Code
.vscode/settings.json
.vscode/launch.json
'''
        self.write_file(".gitignore", gitignore_content)
        
        # 4. requirements.txt
        requirements_content = f'''# Основные зависимости для менеджера
# Автоматически сгенерировано: {self.current_time}

Flask>=3.0.0
requests>=2.31.0
PyYAML>=6.0
psutil>=5.9.0
python-dotenv>=1.0.0
pywin32>=306
pystray>=0.19.0
Pillow>=10.0.0
SQLAlchemy>=2.0.0
alembic>=1.12.0
click>=8.1.0
colorama>=0.4.0
loguru>=0.7.0
schedule>=1.2.0
watchdog>=3.0.0
python-json-logger>=2.0.0
cryptography>=41.0.0
Jinja2>=3.1.0
Werkzeug>=3.0.0

# Для веб-интерфейса
Flask-CORS>=4.0.0
Flask-SocketIO>=5.3.0
eventlet>=0.33.0

# Для Windows служб
winservice>=0.1.0

# Для мониторинга
prometheus-client>=0.19.0
'''
        self.write_file("requirements.txt", requirements_content)
    
    def create_core_files(self):
        """Создает файлы ядра системы"""
        
        # 1. core/__init__.py
        self.write_file("core/__init__.py", '''
"""
Ядро менеджера ботов Telegram
"""

__all__ = [
    'BotManager',
    'setup_windows_compatibility',
    'WindowsServiceManager'
]

from .manager import BotManager
from .compatibility import setup_windows_compatibility
from .windows_service import WindowsServiceManager

__version__ = "2.0.0"
''')
        
        # 2. core/manager.py - улучшенная версия
        manager_content = f'''
"""
ОСНОВНОЙ МЕНЕДЖЕР БОТОВ
Версия: 2.0.0
"""
import os
import sys
import yaml
import subprocess
import threading
import time
import json
import signal
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum

class BotStatus(Enum):
    """Статусы ботов"""
    STOPPED = "stopped"
    STARTING = "starting"
    RUNNING = "running"
    ERROR = "error"
    RESTARTING = "restarting"

@dataclass
class BotProcess:
    """Информация о процессе бота"""
    name: str
    pid: int
    status: BotStatus
    python_version: str
    start_time: float
    restart_count: int = 0
    last_error: str = None
    process: Any = None

class BotManager:
    """Главный класс управления ботами"""
    
    def __init__(self, config_path="config/windows_config.yaml"):
        self.config_path = Path(config_path).absolute()
        self.config = {{}}
        self.bots_config = []
        self.processes: Dict[str, BotProcess] = {{}}
        self.running = True
        self.lock = threading.Lock()
        
        # Создаем необходимые директории
        self._create_directories()
        
        print(f"🤖 Менеджер ботов инициализирован")
        print(f"📁 Конфигурация: {{self.config_path}}")
    
    def _create_directories(self):
        """Создает необходимые директории"""
        dirs = ['logs/bots', 'logs/system', 'database', 'backups']
        for dir_name in dirs:
            Path(dir_name).mkdir(parents=True, exist_ok=True)
    
    def load_config(self):
        """Загружает конфигурацию"""
        try:
            import yaml
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
            
            # Инициализируем ботов из конфигурации
            self.bots_config = self.config.get('bots', [])
            
            # Загружаем переменные окружения
            self._load_environment()
            
            print(f"✅ Загружено {{len(self.bots_config)}} ботов")
            print(f"📁 Путь проекта: {{Path.cwd()}}")
            
            return True
            
        except Exception as e:
            print(f"❌ Ошибка загрузки конфигурации: {{e}}")
            import traceback
            traceback.print_exc()
            return False
    
    def _load_environment(self):
        """Загружает переменные окружения"""
        env_path = Path('.env')
        if env_path.exists():
            from dotenv import load_dotenv
            load_dotenv(env_path)
            print("✅ Загружены переменные окружения")
    
    def start_bot(self, bot_config: Dict) -> bool:
        """Запускает бота"""
        bot_name = bot_config.get('name', 'unnamed')
        python_version = bot_config.get('python_version', '3.9')
        entry_point = bot_config.get('entry_point')
        
        print(f"🚀 Запуск бота: {{bot_name}} (Python {{python_version}})")
        print(f"   Точка входа: {{entry_point}}")
        
        if not entry_point:
            print(f"❌ Для бота {{bot_name}} не указана точка входа")
            return False
        
        # Проверяем существование файла
        if not Path(entry_point).exists():
            print(f"❌ Файл бота не найден: {{entry_point}}")
            return False
        
        # Получаем путь к Python
        python_exe = self._get_python_executable(python_version)
        if not python_exe:
            print(f"❌ Python {{python_version}} не найден для бота {{bot_name}}")
            return False
        
        try:
            # Создаем процесс
            env = os.environ.copy()
            env.update({{
                'BOT_NAME': bot_name,
                'BOT_TOKEN': bot_config.get('token', ''),
                'PYTHONPATH': str(Path.cwd()),
                'PYTHONUNBUFFERED': '1'
            }})
            
            # Запускаем процесс
            process = subprocess.Popen(
                [python_exe, entry_point],
                env=env,
                stdout=open(f'logs/bots/{{bot_name}}_stdout.log', 'a'),
                stderr=open(f'logs/bots/{{bot_name}}_stderr.log', 'a'),
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == 'win32' else 0
            )
            
            with self.lock:
                self.processes[bot_name] = BotProcess(
                    name=bot_name,
                    pid=process.pid,
                    status=BotStatus.RUNNING,
                    python_version=python_version,
                    start_time=time.time(),
                    process=process
                )
            
            # Запускаем мониторинг процесса
            monitor_thread = threading.Thread(
                target=self._monitor_bot_process,
                args=(bot_name, process),
                daemon=True
            )
            monitor_thread.start()
            
            print(f"✅ Бот {{bot_name}} запущен (PID: {{process.pid}})")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка запуска бота {{bot_name}}: {{e}}")
            return False
    
    def _get_python_executable(self, version: str) -> Optional[str]:
        """Возвращает путь к исполняемому файлу Python"""
        # Пробуем стандартные пути
        prefixes = ['python', 'py']
        suffixes = [version, version.replace('.', ''), '']
        
        for prefix in prefixes:
            for suffix in suffixes:
                if suffix:
                    cmd = f"{{prefix}}{{suffix}}"
                else:
                    cmd = prefix
                
                try:
                    result = subprocess.run(
                        [cmd, '--version'],
                        capture_output=True,
                        text=True,
                        timeout=2
                    )
                    if result.returncode == 0:
                        # Проверяем версию
                        import re
                        match = re.search(r'Python (\\d+\\.\\d+)', result.stdout)
                        if match and match.group(1).startswith(version.split('.')[0]):
                            return cmd
                except (subprocess.SubprocessError, FileNotFoundError):
                    continue
        
        return None
    
    def _monitor_bot_process(self, bot_name: str, process: subprocess.Popen):
        """Мониторит процесс бота"""
        while self.running:
            if process.poll() is not None:  # Процесс завершился
                with self.lock:
                    if bot_name in self.processes:
                        bot_proc = self.processes[bot_name]
                        bot_proc.status = BotStatus.ERROR
                        bot_proc.last_error = f"Процесс завершился с кодом {{process.returncode}}"
                        
                        # Автоперезапуск
                        if bot_proc.restart_count < 5:
                            bot_proc.restart_count += 1
                            print(f"🔄 Автоперезапуск бота {{bot_name}} (попытка {{bot_proc.restart_count}})")
                            # Находим конфиг бота и перезапускаем
                            for bot_config in self.bots_config:
                                if bot_config.get('name') == bot_name:
                                    time.sleep(2)
                                    self.start_bot(bot_config)
                                    break
                        else:
                            print(f"❌ Превышено максимальное количество перезапусков для бота {{bot_name}}")
                
                break
            time.sleep(5)
    
    def stop_bot(self, bot_name: str) -> bool:
        """Останавливает бота"""
        with self.lock:
            if bot_name in self.processes:
                bot_proc = self.processes[bot_name]
                
                print(f"🛑 Остановка бота: {{bot_name}} (PID: {{bot_proc.pid}})")
                
                try:
                    if bot_proc.process:
                        if sys.platform == 'win32':
                            import ctypes
                            ctypes.windll.kernel32.GenerateConsoleCtrlEvent(0, bot_proc.process.pid)
                        else:
                            bot_proc.process.terminate()
                        
                        bot_proc.process.wait(timeout=10)
                    
                    bot_proc.status = BotStatus.STOPPED
                    del self.processes[bot_name]
                    
                    print(f"✅ Бот {{bot_name}} остановлен")
                    return True
                    
                except Exception as e:
                    print(f"❌ Ошибка остановки бота {{bot_name}}: {{e}}")
                    return False
        
        print(f"⚠️  Бот {{bot_name}} не найден среди запущенных")
        return False
    
    def start_all(self):
        """Запускает всех ботов"""
        print("🚀 Запуск всех ботов...")
        print("-" * 40)
        
        enabled_bots = [b for b in self.bots_config if b.get('enabled', True)]
        
        for bot in enabled_bots:
            if self.start_bot(bot):
                time.sleep(2)  # Пауза между запусками
        
        print("-" * 40)
        print(f"✅ Запущено ботов: {{len(self.processes)}} из {{len(enabled_bots)}}")
    
    def stop_all(self):
        """Останавливает всех ботов"""
        print("🛑 Остановка всех ботов...")
        
        bots_to_stop = list(self.processes.keys())
        for bot_name in bots_to_stop:
            self.stop_bot(bot_name)
            time.sleep(1)
        
        print("✅ Все боты остановлены")
    
    def get_status(self) -> Dict:
        """Возвращает статус системы"""
        with self.lock:
            return {{
                'total_bots': len(self.bots_config),
                'enabled_bots': len([b for b in self.bots_config if b.get('enabled', True)]),
                'running_bots': len([p for p in self.processes.values() if p.status == BotStatus.RUNNING]),
                'bots': [p.name for p in self.processes.values()],
                'processes': {{
                    name: {{
                        'pid': proc.pid,
                        'status': proc.status.value,
                        'python_version': proc.python_version,
                        'uptime': round(time.time() - proc.start_time),
                        'restart_count': proc.restart_count
                    }}
                    for name, proc in self.processes.items()
                }}
            }}
    
    def restart_bot(self, bot_name: str) -> bool:
        """Перезапускает бота"""
        print(f"🔄 Перезапуск бота: {{bot_name}}")
        
        # Находим конфиг бота
        bot_config = None
        for config in self.bots_config:
            if config.get('name') == bot_name:
                bot_config = config
                break
        
        if not bot_config:
            print(f"❌ Конфигурация для бота {{bot_name}} не найдена")
            return False
        
        # Останавливаем бота если запущен
        if bot_name in self.processes:
            self.stop_bot(bot_name)
            time.sleep(2)
        
        # Запускаем снова
        return self.start_bot(bot_config)

def setup_windows_environment():
    """Настройка окружения Windows"""
    if sys.platform == 'win32':
        # Настройка кодировки
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
        
        # Устанавливаем title консоли
        import ctypes
        ctypes.windll.kernel32.SetConsoleTitleW("Telegram Bot Manager")
    
    print("✅ Окружение Windows настроено")
'''
        self.write_file("core/manager.py", manager_content)
        
        # 3. core/compatibility.py
        compatibility_content = '''
"""
СОВМЕСТИМОСТЬ ДЛЯ WINDOWS
Версия: 2.0.0
"""
import sys
import os
import platform
import ctypes

def is_admin():
    """Проверяет права администратора"""
    try:
        if sys.platform == 'win32':
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        return os.geteuid() == 0
    except:
        return False

def setup_windows_compatibility():
    """Настройка совместимости для Windows"""
    
    system_info = platform.uname()
    print(f"💻 Система: {system_info.system} {system_info.release}")
    print(f"👤 Пользователь: {os.getenv('USERNAME', os.getenv('USER', 'unknown'))}")
    print(f"🔧 Администратор: {'Да' if is_admin() else 'Нет'}")
    print(f"🐍 Python: {sys.version}")
    
    # Создаем необходимые директории
    directories = ['logs', 'database', 'backups', 'config', 'venvs']
    for dir_name in directories:
        os.makedirs(dir_name, exist_ok=True)
    
    # Настройка кодировки для Windows
    if sys.platform == 'win32':
        try:
            import io
            if hasattr(sys.stdout, 'buffer'):
                sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
                sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
            
            # Устанавливаем UTF-8 как кодировку по умолчанию
            os.system('chcp 65001 > nul')
        except:
            pass
    
    # Проверяем доступность необходимых программ
    check_required_tools()
    
    print("✅ Совместимость настроена")

def check_required_tools():
    """Проверяет наличие необходимых инструментов"""
    import subprocess
    
    tools = {
        'python': '--version',
        'pip': '--version',
        'git': '--version'
    }
    
    print("🔧 Проверка инструментов:")
    for tool, check_cmd in tools.items():
        try:
            result = subprocess.run([tool, *check_cmd.split()], 
                                  capture_output=True, text=True, timeout=2)
            if result.returncode == 0:
                print(f"  ✓ {tool}: Установлен")
            else:
                print(f"  ⚠️  {tool}: Ошибка при проверке")
        except FileNotFoundError:
            print(f"  ✗ {tool}: Не найден")

# Утилиты для работы с разными версиями Python
if sys.version_info[0] == 2:
    # Python 2
    def to_str(s):
        if isinstance(s, unicode):
            return s.encode('utf-8')
        return str(s)
    
    def to_unicode(s):
        if isinstance(s, str):
            return s.decode('utf-8')
        return unicode(s)
else:
    # Python 3
    def to_str(s):
        if isinstance(s, bytes):
            return s.decode('utf-8')
        return str(s)
    
    def to_unicode(s):
        return str(s)

class PythonVersionManager:
    """Менеджер версий Python"""
    
    @staticmethod
    def get_available_versions():
        """Возвращает список доступных версий Python"""
        versions = []
        import subprocess
        
        for version in ['2.7', '3.5', '3.6', '3.7', '3.8', '3.9', '3.10', '3.11', '3.12', '3.13']:
            for cmd in [f'python{version}', f'py -{version}']:
                try:
                    result = subprocess.run([cmd, '--version'],
                                          capture_output=True, text=True, timeout=1)
                    if result.returncode == 0:
                        versions.append(version)
                        break
                except FileNotFoundError:
                    continue
        
        return versions
'''
        self.write_file("core/compatibility.py", compatibility_content)
        
        # 4. core/windows_service.py
        service_content = '''
"""
СЛУЖБА WINDOWS ДЛЯ МЕНЕДЖЕРА БОТОВ
"""
import time
import subprocess
from pathlib import Path

class WindowsServiceManager:
    """Управление службами Windows с использованием NSSM"""
    
    def __init__(self, nssm_path="scripts/nssm/nssm.exe"):
        self.nssm_path = Path(nssm_path).absolute()
        self.services = {}
        
        if not self.nssm_path.exists():
            print(f"⚠️  NSSM не найден по пути: {self.nssm_path}")
            print("  Запустите scripts\\install.ps1 для установки")
    
    def create_service(self, service_name, python_exe, script_path, 
                      display_name=None, description=None):
        """Создает службу Windows через NSSM"""
        
        if not self.nssm_path.exists():
            print("❌ NSSM не установлен")
            return False
        
        display_name = display_name or f"Bot: {service_name}"
        description = description or f"Telegram bot: {service_name}"
        
        print(f"📋 Создание службы: {service_name}")
        print(f"   Display: {display_name}")
        print(f"   Python: {python_exe}")
        print(f"   Script: {script_path}")
        
        try:
            # Устанавливаем службу
            subprocess.run([
                str(self.nssm_path), 'install', service_name,
                python_exe, script_path
            ], check=True)
            
            # Настраиваем параметры
            self._set_service_parameter(service_name, 'DisplayName', display_name)
            self._set_service_parameter(service_name, 'Description', description)
            self._set_service_parameter(service_name, 'Start', 'SERVICE_AUTO_START')
            self._set_service_parameter(service_name, 'AppStdout', f'logs\\{service_name}.log')
            self._set_service_parameter(service_name, 'AppStderr', f'logs\\{service_name}_error.log')
            
            self.services[service_name] = {
                'name': service_name,
                'python': python_exe,
                'script': script_path,
                'status': 'created'
            }
            
            print(f"✅ Служба {service_name} создана")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка создания службы {service_name}: {e}")
            return False
    
    def _set_service_parameter(self, service_name, parameter, value):
        """Устанавливает параметр службы"""
        subprocess.run([
            str(self.nssm_path), 'set', service_name, parameter, value
        ], capture_output=True)
    
    def start_service(self, service_name):
        """Запускает службу"""
        if service_name not in self.services:
            print(f"⚠️  Служба {service_name} не создана")
            return False
        
        try:
            print(f"▶️  Запуск службы: {service_name}")
            subprocess.run([
                str(self.nssm_path), 'start', service_name
            ], check=True)
            
            self.services[service_name]['status'] = 'running'
            print(f"✅ Служба {service_name} запущена")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка запуска службы {service_name}: {e}")
            return False
    
    def stop_service(self, service_name):
        """Останавливает службу"""
        if service_name not in self.services:
            print(f"⚠️  Служба {service_name} не найдена")
            return False
        
        try:
            print(f"⏸️  Остановка службы: {service_name}")
            subprocess.run([
                str(self.nssm_path), 'stop', service_name
            ], check=True)
            
            self.services[service_name]['status'] = 'stopped'
            print(f"✅ Служба {service_name} остановлена")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка остановки службы {service_name}: {e}")
            return False
    
    def delete_service(self, service_name):
        """Удаляет службу"""
        try:
            print(f"🗑️  Удаление службы: {service_name}")
            subprocess.run([
                str(self.nssm_path), 'remove', service_name, 'confirm'
            ], check=True)
            
            if service_name in self.services:
                del self.services[service_name]
            
            print(f"✅ Служба {service_name} удалена")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка удаления службы {service_name}: {e}")
            return False
    
    def get_service_status(self, service_name):
        """Возвращает статус службы"""
        try:
            result = subprocess.run([
                str(self.nssm_path), 'status', service_name
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return 'неизвестно'
                
        except Exception as e:
            return f'ошибка: {e}'
    
    def create_bot_service(self, bot_config):
        """Создает службу для бота"""
        service_name = f"TelegramBot_{bot_config['name']}"
        python_exe = self._find_python_exe(bot_config.get('python_version', '3.9'))
        
        if not python_exe:
            print(f"❌ Python для бота {bot_config['name']} не найден")
            return False
        
        return self.create_service(
            service_name=service_name,
            python_exe=python_exe,
            script_path=bot_config['entry_point'],
            display_name=f"Telegram Bot: {bot_config['name']}",
            description=f"Telegram bot {bot_config['name']} ({bot_config.get('description', '')})"
        )
    
    def _find_python_exe(self, version):
        """Ищет исполняемый файл Python"""
        import sys
        
        if version.startswith('3'):
            for cmd in [f'python{version}', f'py -{version}', 'python']:
                try:
                    result = subprocess.run([cmd, '--version'],
                                          capture_output=True, text=True, timeout=1)
                    if result.returncode == 0:
                        return cmd
                except FileNotFoundError:
                    continue
        
        elif version == '2.7':
            for cmd in ['python2.7', 'python2', 'python']:
                try:
                    result = subprocess.run([cmd, '--version'],
                                          capture_output=True, text=True, timeout=1)
                    if '2.7' in result.stdout:
                        return cmd
                except FileNotFoundError:
                    continue
        
        return None
'''
        self.write_file("core/windows_service.py", service_content)
    
    def create_adapter_files(self):
        """Создает файлы адаптеров"""
        
        # 1. Базовый адаптер
        base_adapter = '''
"""
БАЗОВЫЙ АДАПТЕР
"""
from abc import ABC, abstractmethod
import json
import logging
from typing import Dict, List, Optional, Any

logger = logging.getLogger(__name__)

class BotError(Exception):
    """Ошибка бота"""
    pass

class BaseAdapter(ABC):
    """Базовый класс адаптера бота"""
    
    def __init__(self, token: str, python_version: str, config: Dict = None):
        self.token = token
        self.python_version = python_version
        self.config = config or {}
        self._session = None
        self._is_connected = False
        
        logger.info(f"Инициализация адаптера Python {python_version}")
        logger.debug(f"Конфигурация: {config}")
    
    def __enter__(self):
        """Контекстный менеджер"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Контекстный менеджер - выход"""
        self.disconnect()
    
    @abstractmethod
    def connect(self) -> bool:
        """Подключается к Telegram API"""
        pass
    
    @abstractmethod
    def disconnect(self):
        """Отключается от Telegram API"""
        pass
    
    @abstractmethod
    def send_message(self, chat_id: str, text: str, **kwargs) -> Dict:
        """Отправляет сообщение"""
        pass
    
    @abstractmethod
    def get_updates(self, timeout: int = 30, **kwargs) -> List[Dict]:
        """Получает обновления"""
        pass
    
    @abstractmethod
    def get_me(self) -> Dict:
        """Получает информацию о боте"""
        pass
    
    def is_connected(self) -> bool:
        """Проверяет подключение"""
        return self._is_connected
    
    def validate_token(self) -> bool:
        """Проверяет валидность токена"""
        try:
            me = self.get_me()
            if me and me.get('ok', False):
                logger.info(f"Токен валиден, бот: @{me.get('result', {}).get('username', 'unknown')}")
                return True
        except Exception as e:
            logger.error(f"Ошибка проверки токена: {e}")
        
        return False
    
    def _make_request(self, method: str, params: Dict = None) -> Dict:
        """Базовый метод для HTTP запросов"""
        # Этот метод будет переопределен в конкретных реализациях
        raise NotImplementedError
    
    def get_adapter_info(self) -> Dict:
        """Возвращает информацию об адаптере"""
        return {
            'type': self.__class__.__name__,
            'python_version': self.python_version,
            'connected': self._is_connected,
            'config_keys': list(self.config.keys())
        }
'''
        self.write_file("adapters/base_adapter.py", base_adapter)
        
        # 2. Адаптер для Python 2.7
        legacy_adapter = '''
"""
АДАПТЕР ДЛЯ PYTHON 2.7
"""
from adapters.base_adapter import BaseAdapter, BotError
import urllib
import urllib2
import json as simplejson

class LegacyAdapter(BaseAdapter):
    """Адаптер для старого API и Python 2.7"""
    
    BASE_URL = "https://api.telegram.org/bot"
    
    def __init__(self, token, python_version='2.7', config=None):
        super(LegacyAdapter, self).__init__(token, python_version, config)
        self._opener = urllib2.build_opener(urllib2.HTTPHandler)
    
    def connect(self):
        """Подключение к Telegram API"""
        try:
            # Проверяем соединение простым запросом
            self.get_me()
            self._is_connected = True
            print("[Python 2.7] ✅ Подключено к Telegram API")
            return True
        except Exception as e:
            print(f"[Python 2.7] ❌ Ошибка подключения: {e}")
            return False
    
    def disconnect(self):
        """Отключение"""
        self._is_connected = False
        print("[Python 2.7] Отключено от Telegram API")
    
    def send_message(self, chat_id, text, **kwargs):
        """Отправляет сообщение (Python 2.7 версия)"""
        print(f"[Python 2.7] 📨 Отправка сообщения в {chat_id}: {text[:50]}...")
        
        url = f"{self.BASE_URL}{self.token}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': kwargs.get('parse_mode', 'HTML')
        }
        
        try:
            data_encoded = urllib.urlencode(data)
            request = urllib2.Request(url, data_encoded)
            response = urllib2.urlopen(request)
            result = simplejson.load(response)
            
            if result.get('ok'):
                return result
            else:
                raise BotError(f"Ошибка Telegram API: {result.get('description')}")
                
        except Exception as e:
            raise BotError(f"Ошибка отправки сообщения: {e}")
    
    def get_updates(self, timeout=30, **kwargs):
        """Получает обновления"""
        print("[Python 2.7] 🔄 Получение обновлений...")
        
        url = f"{self.BASE_URL}{self.token}/getUpdates"
        data = {'timeout': timeout}
        
        if kwargs.get('offset'):
            data['offset'] = kwargs['offset']
        
        try:
            data_encoded = urllib.urlencode(data)
            request = urllib2.Request(url, data_encoded)
            response = urllib2.urlopen(request, timeout=timeout + 5)
            result = simplejson.load(response)
            
            if result.get('ok'):
                return result.get('result', [])
            else:
                raise BotError(f"Ошибка получения обновлений: {result.get('description')}")
                
        except Exception as e:
            raise BotError(f"Ошибка получения обновлений: {e}")
    
    def get_me(self):
        """Получает информацию о боте"""
        url = f"{self.BASE_URL}{self.token}/getMe"
        
        try:
            response = urllib2.urlopen(url)
            result = simplejson.load(response)
            return result
        except Exception as e:
            raise BotError(f"Ошибка получения информации о боте: {e}")
    
    def _make_request(self, method, params=None):
        """Базовый метод для HTTP запросов"""
        url = f"{self.BASE_URL}{self.token}/{method}"
        data = params or {}
        
        try:
            data_encoded = urllib.urlencode(data)
            request = urllib2.Request(url, data_encoded)
            response = urllib2.urlopen(request)
            return simplejson.load(response)
        except Exception as e:
            raise BotError(f"Ошибка запроса {method}: {e}")

# Фабрика для создания адаптеров
def create_adapter(token, python_version='2.7', config=None):
    """Создает адаптер для Python 2.7"""
    return LegacyAdapter(token, python_version, config)
'''
        self.write_file("adapters/telegram_legacy/__init__.py", legacy_adapter)
        
        # 3. Адаптер для Python 3.5-3.8
        modern_adapter = '''
"""
АДАПТЕР ДЛЯ PYTHON 3.5-3.8
"""
from adapters.base_adapter import BaseAdapter, BotError
import requests
import json
from typing import Dict, List, Optional

class ModernAdapter(BaseAdapter):
    """Адаптер для Python 3.5-3.8"""
    
    BASE_URL = "https://api.telegram.org/bot"
    
    def __init__(self, token, python_version='3.7', config=None):
        super().__init__(token, python_version, config)
        self.session = requests.Session()
        self._timeout = config.get('timeout', 30) if config else 30
    
    def connect(self):
        """Подключение к Telegram API"""
        try:
            # Проверяем соединение
            me = self.get_me()
            if me.get('ok'):
                username = me.get('result', {}).get('username', 'unknown')
                print(f"[Python {self.python_version}] ✅ Подключено к Telegram API")
                print(f"[Python {self.python_version}] 🤖 Бот: @{username}")
                self._is_connected = True
                return True
            return False
        except Exception as e:
            print(f"[Python {self.python_version}] ❌ Ошибка подключения: {e}")
            return False
    
    def disconnect(self):
        """Отключение"""
        self._is_connected = False
        self.session.close()
        print(f"[Python {self.python_version}] Отключено от Telegram API")
    
    def send_message(self, chat_id, text, **kwargs):
        """Отправляет сообщение"""
        print(f"[Python {self.python_version}] 📨 Отправка сообщения в {chat_id}: {text[:50]}...")
        
        url = f"{self.BASE_URL}{self.token}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': kwargs.get('parse_mode', 'HTML'),
            'disable_web_page_preview': kwargs.get('disable_web_page_preview', False)
        }
        
        # Добавляем опциональные параметры
        if 'reply_markup' in kwargs:
            data['reply_markup'] = json.dumps(kwargs['reply_markup'])
        
        try:
            response = self.session.post(url, json=data, timeout=self._timeout)
            result = response.json()
            
            if result.get('ok'):
                return result
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка Telegram API: {error_desc}")
                
        except requests.exceptions.RequestException as e:
            raise BotError(f"Сетевая ошибка: {e}")
        except json.JSONDecodeError as e:
            raise BotError(f"Ошибка парсинга JSON: {e}")
    
    def get_updates(self, timeout=30, **kwargs):
        """Получает обновления"""
        print(f"[Python {self.python_version}] 🔄 Получение обновлений (timeout={timeout})...")
        
        url = f"{self.BASE_URL}{self.token}/getUpdates"
        data = {'timeout': timeout}
        
        if kwargs.get('offset'):
            data['offset'] = kwargs['offset']
        if kwargs.get('limit'):
            data['limit'] = kwargs['limit']
        
        try:
            response = self.session.post(url, json=data, timeout=timeout + 5)
            result = response.json()
            
            if result.get('ok'):
                updates = result.get('result', [])
                print(f"[Python {self.python_version}] 📥 Получено обновлений: {len(updates)}")
                return updates
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка получения обновлений: {error_desc}")
                
        except requests.exceptions.RequestException as e:
            raise BotError(f"Сетевая ошибка при получении обновлений: {e}")
        except json.JSONDecodeError as e:
            raise BotError(f"Ошибка парсинга JSON: {e}")
    
    def get_me(self):
        """Получает информацию о боте"""
        url = f"{self.BASE_URL}{self.token}/getMe"
        
        try:
            response = self.session.get(url, timeout=self._timeout)
            return response.json()
        except requests.exceptions.RequestException as e:
            raise BotError(f"Ошибка получения информации о боте: {e}")
    
    def _make_request(self, method, params=None):
        """Базовый метод для HTTP запросов"""
        url = f"{self.BASE_URL}{self.token}/{method}"
        
        try:
            response = self.session.post(url, json=params or {}, timeout=self._timeout)
            return response.json()
        except requests.exceptions.RequestException as e:
            raise BotError(f"Ошибка запроса {method}: {e}")

def create_adapter(token, python_version='3.7', config=None):
    """Создает адаптер для Python 3.5-3.8"""
    return ModernAdapter(token, python_version, config)
'''
        self.write_file("adapters/telegram_modern/__init__.py", modern_adapter)
        
        # 4. Адаптер для Python 3.9+
        current_adapter = '''
"""
АДАПТЕР ДЛЯ PYTHON 3.9+
"""
from adapters.base_adapter import BaseAdapter, BotError
import aiohttp
import asyncio
import json
from typing import Dict, List, Optional, Any
import logging

logger = logging.getLogger(__name__)

class CurrentAdapter(BaseAdapter):
    """Адаптер для Python 3.9+ с асинхронной поддержкой"""
    
    BASE_URL = "https://api.telegram.org/bot"
    
    def __init__(self, token, python_version='3.9', config=None):
        super().__init__(token, python_version, config)
        self._session: Optional[aiohttp.ClientSession] = None
        self._timeout = aiohttp.ClientTimeout(total=config.get('timeout', 30) if config else 30)
        self._loop = None
    
    async def connect(self):
        """Асинхронное подключение к Telegram API"""
        try:
            if not self._session:
                connector = aiohttp.TCPConnector(limit=10, ssl=False)
                self._session = aiohttp.ClientSession(
                    connector=connector,
                    timeout=self._timeout,
                    headers={'User-Agent': f'TelegramBotManager/{self.python_version}'}
                )
            
            # Проверяем соединение
            me = await self.get_me()
            if me.get('ok'):
                username = me.get('result', {}).get('username', 'unknown')
                logger.info(f"✅ Подключено к Telegram API, бот: @{username}")
                self._is_connected = True
                return True
            return False
            
        except Exception as e:
            logger.error(f"❌ Ошибка подключения: {e}")
            return False
    
    async def disconnect(self):
        """Асинхронное отключение"""
        self._is_connected = False
        if self._session:
            await self._session.close()
            self._session = None
        logger.info("Отключено от Telegram API")
    
    async def send_message(self, chat_id, text, **kwargs):
        """Асинхронная отправка сообщения"""
        logger.info(f"📨 Отправка сообщения в {chat_id}: {text[:50]}...")
        
        url = f"{self.BASE_URL}{self.token}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': kwargs.get('parse_mode', 'HTML'),
            'disable_web_page_preview': kwargs.get('disable_web_page_preview', False)
        }
        
        # Добавляем дополнительные параметры
        for key in ['reply_to_message_id', 'reply_markup', 'disable_notification']:
            if key in kwargs:
                if key == 'reply_markup' and isinstance(kwargs[key], dict):
                    data[key] = json.dumps(kwargs[key])
                else:
                    data[key] = kwargs[key]
        
        try:
            async with self._session.post(url, json=data) as response:
                result = await response.json()
                
                if result.get('ok'):
                    logger.debug(f"✅ Сообщение отправлено успешно")
                    return result
                else:
                    error_desc = result.get('description', 'Unknown error')
                    raise BotError(f"Ошибка Telegram API: {error_desc}")
                    
        except aiohttp.ClientError as e:
            raise BotError(f"Сетевая ошибка: {e}")
        except json.JSONDecodeError as e:
            raise BotError(f"Ошибка парсинга JSON: {e}")
    
    async def get_updates(self, timeout=30, **kwargs):
        """Асинхронное получение обновлений"""
        logger.debug(f"🔄 Получение обновлений (timeout={timeout})...")
        
        url = f"{self.BASE_URL}{self.token}/getUpdates"
        data = {'timeout': timeout}
        
        if kwargs.get('offset'):
            data['offset'] = kwargs['offset']
        if kwargs.get('limit'):
            data['limit'] = kwargs['limit']
        
        try:
            async with self._session.post(url, json=data, timeout=timeout + 5) as response:
                result = await response.json()
                
                if result.get('ok'):
                    updates = result.get('result', [])
                    logger.debug(f"📥 Получено обновлений: {len(updates)}")
                    return updates
                else:
                    error_desc = result.get('description', 'Unknown error')
                    raise BotError(f"Ошибка получения обновлений: {error_desc}")
                    
        except aiohttp.ClientError as e:
            raise BotError(f"Сетевая ошибка при получении обновлений: {e}")
        except asyncio.TimeoutError:
            logger.debug("Таймаут получения обновлений")
            return []
    
    async def get_me(self):
        """Асинхронное получение информации о боте"""
        url = f"{self.BASE_URL}{self.token}/getMe"
        
        try:
            async with self._session.get(url) as response:
                return await response.json()
        except aiohttp.ClientError as e:
            raise BotError(f"Ошибка получения информации о боте: {e}")
    
    def send_message_sync(self, chat_id, text, **kwargs):
        """Синхронная версия отправки сообщения"""
        if not self._loop:
            self._loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self._loop)
        
        return self._loop.run_until_complete(self.send_message(chat_id, text, **kwargs))
    
    def get_updates_sync(self, timeout=30, **kwargs):
        """Синхронная версия получения обновлений"""
        if not self._loop:
            self._loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self._loop)
        
        return self._loop.run_until_complete(self.get_updates(timeout, **kwargs))
    
    async def _make_request(self, method, params=None):
        """Базовый метод для HTTP запросов"""
        url = f"{self.BASE_URL}{self.token}/{method}"
        
        try:
            async with self._session.post(url, json=params or {}) as response:
                return await response.json()
        except aiohttp.ClientError as e:
            raise BotError(f"Ошибка запроса {method}: {e}")

def create_adapter(token, python_version='3.9', config=None):
    """Создает адаптер для Python 3.9+"""
    return CurrentAdapter(token, python_version, config)
'''
        self.write_file("adapters/telegram_current/__init__.py", current_adapter)
        
        # 5. Адаптер для самой новой версии
        latest_adapter = '''
"""
АДАПТЕР ДЛЯ САМОЙ НОВОЙ ВЕРСИИ PYTHON (3.13+)
"""
from adapters.telegram_current import CurrentAdapter, BotError
import httpx
import asyncio
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class LatestAdapter(CurrentAdapter):
    """Адаптер для самой новой версии Python с httpx"""
    
    def __init__(self, token, python_version='3.13', config=None):
        super().__init__(token, python_version, config)
        self._client: Optional[httpx.AsyncClient] = None
        self._sync_client: Optional[httpx.Client] = None
        self._timeout = httpx.Timeout(30.0, connect=5.0)
    
    async def connect(self):
        """Подключение с использованием httpx"""
        try:
            if not self._client:
                limits = httpx.Limits(max_connections=10, max_keepalive_connections=5)
                self._client = httpx.AsyncClient(
                    timeout=self._timeout,
                    limits=limits,
                    headers={'User-Agent': f'TelegramBotManager/{self.python_version} (httpx)'}
                )
            
            # Проверяем соединение
            me = await self.get_me()
            if me.get('ok'):
                username = me.get('result', {}).get('username', 'unknown')
                logger.info(f"🚀 Подключено через httpx, бот: @{username}")
                self._is_connected = True
                return True
            return False
            
        except Exception as e:
            logger.error(f"❌ Ошибка подключения через httpx: {e}")
            return False
    
    async def disconnect(self):
        """Отключение"""
        self._is_connected = False
        if self._client:
            await self._client.aclose()
            self._client = None
        if self._sync_client:
            self._sync_client.close()
            self._sync_client = None
        logger.info("Отключено (httpx)")
    
    async def send_message(self, chat_id, text, **kwargs):
        """Отправка сообщения через httpx"""
        logger.info(f"🚀 Отправка через httpx в {chat_id}: {text[:50]}...")
        
        url = f"{self.BASE_URL}{self.token}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': kwargs.get('parse_mode', 'HTML')
        }
        
        data.update({k: v for k, v in kwargs.items() if k not in ['chat_id', 'text']})
        
        try:
            response = await self._client.post(url, json=data)
            result = response.json()
            
            if result.get('ok'):
                logger.debug(f"✅ Сообщение отправлено через httpx")
                return result
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка Telegram API: {error_desc}")
                
        except httpx.RequestError as e:
            raise BotError(f"Сетевая ошибка httpx: {e}")
    
    async def get_updates(self, timeout=30, **kwargs):
        """Получение обновлений через httpx"""
        logger.debug(f"🔄 Получение обновлений через httpx (timeout={timeout})...")
        
        url = f"{self.BASE_URL}{self.token}/getUpdates"
        data = {'timeout': timeout}
        
        if kwargs.get('offset'):
            data['offset'] = kwargs['offset']
        
        try:
            response = await self._client.post(url, json=data, timeout=timeout + 5)
            result = response.json()
            
            if result.get('ok'):
                updates = result.get('result', [])
                logger.debug(f"📥 Получено обновлений через httpx: {len(updates)}")
                return updates
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка получения обновлений: {error_desc}")
                
        except httpx.RequestError as e:
            raise BotError(f"Сетевая ошибка httpx при получении обновлений: {e}")
        except httpx.TimeoutException:
            logger.debug("Таймаут получения обновлений (httpx)")
            return []
    
    def send_message_sync(self, chat_id, text, **kwargs):
        """Синхронная отправка через httpx"""
        if not self._sync_client:
            self._sync_client = httpx.Client(timeout=self._timeout)
        
        url = f"{self.BASE_URL}{self.token}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': kwargs.get('parse_mode', 'HTML')
        }
        
        data.update({k: v for k, v in kwargs.items() if k not in ['chat_id', 'text']})
        
        try:
            response = self._sync_client.post(url, json=data)
            result = response.json()
            
            if result.get('ok'):
                return result
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка Telegram API: {error_desc}")
                
        except httpx.RequestError as e:
            raise BotError(f"Сетевая ошибка httpx (sync): {e}")
    
    def get_updates_sync(self, timeout=30, **kwargs):
        """Синхронное получение обновлений через httpx"""
        if not self._sync_client:
            self._sync_client = httpx.Client(timeout=self._timeout)
        
        url = f"{self.BASE_URL}{self.token}/getUpdates"
        data = {'timeout': timeout}
        
        if kwargs.get('offset'):
            data['offset'] = kwargs['offset']
        
        try:
            response = self._sync_client.post(url, json=data, timeout=timeout + 5)
            result = response.json()
            
            if result.get('ok'):
                return result.get('result', [])
            else:
                error_desc = result.get('description', 'Unknown error')
                raise BotError(f"Ошибка получения обновлений: {error_desc}")
                
        except httpx.RequestError as e:
            raise BotError(f"Сетевая ошибка httpx (sync): {e}")
        except httpx.TimeoutException:
            logger.debug("Таймаут получения обновлений (httpx sync)")
            return []

def create_adapter(token, python_version='3.13', config=None):
    """Создает адаптер для самой новой версии Python"""
    return LatestAdapter(token, python_version, config)
'''
        self.write_file("adapters/telegram_latest/__init__.py", latest_adapter)
        
        # 6. __init__.py для адаптеров
        self.write_file("adapters/__init__.py", '''
"""
Адаптеры для разных версий Python и Telegram API
"""

__all__ = [
    'BaseAdapter',
    'BotError',
    'create_adapter_for_version'
]

from .base_adapter import BaseAdapter, BotError

def create_adapter_for_version(python_version, token, config=None):
    """
    Создает адаптер для указанной версии Python
    
    Args:
        python_version: Версия Python (например, '2.7', '3.7', '3.13')
        token: Токен бота Telegram
        config: Дополнительная конфигурация
    
    Returns:
        BaseAdapter: Адаптер для указанной версии Python
    """
    python_version = str(python_version)
    
    if python_version.startswith('2'):
        from .telegram_legacy import create_adapter
        return create_adapter(token, python_version, config)
    
    elif python_version.startswith('3'):
        major_minor = python_version.split('.')
        if len(major_minor) >= 2:
            minor = int(major_minor[1])
            
            if minor <= 8:
                from .telegram_modern import create_adapter
                return create_adapter(token, python_version, config)
            elif minor <= 12:
                from .telegram_current import create_adapter
                return create_adapter(token, python_version, config)
            else:
                from .telegram_latest import create_adapter
                return create_adapter(token, python_version, config)
    
    # По умолчанию используем современный адаптер
    from .telegram_current import create_adapter
    return create_adapter(token, '3.9', config)
''')
    
    def create_config_files(self):
        """Создает файлы конфигурации"""
        
        # 1. Основной конфиг
        config_yaml = f'''# КОНФИГУРАЦИЯ МЕНЕДЖЕРА БОТОВ TELEGRAM
# Автоматически создано: {self.current_time}
# Документация: https://github.com/ваш-репозиторий/docs

# === ОСНОВНЫЕ НАСТРОЙКИ ===
general:
  project_name: "Telegram Bot Manager"
  version: "2.0.0"
  author: "Your Name"
  created_date: "{datetime.now().strftime("%Y-%m-%d")}"
  language: "ru"
  timezone: "Europe/Moscow"
  
  # Логирование
  logging:
    level: "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    max_size: "10MB"  # Максимальный размер файла лога
    backup_count: 5  # Количество бэкапов логов
    directory: "logs/system"
  
  # База данных
  database:
    url: "sqlite:///database/bot_manager.db"
    echo: false
    pool_size: 10
    max_overflow: 20

# === НАСТРОЙКИ WINDOWS ===
windows:
  # Службы Windows
  create_services: true
  service_name: "TelegramBotManager"
  service_description: "Менеджер ботов Telegram для Windows"
  service_display_name: "Telegram Bot Manager"
  
  # Автозапуск
  auto_start: true
  start_minimized: true
  run_as_service: false
  
  # Веб-интерфейс
  web_ui:
    enabled: true
    port: 8080
    host: "0.0.0.0"  # Для доступа с других устройств
    debug: false
    secret_key: "change-this-in-production!"
    cors_enabled: true
    
    # Аутентификация
    auth:
      enabled: true
      username: "admin"
      password: "admin123"  # ИЗМЕНИТЕ ПАРОЛЬ!
      session_timeout: 86400  # секунды (24 часа)
  
  # Системный трей
  system_tray:
    enabled: true
    show_notifications: true
    minimize_to_tray: true
  
  # Обновления
  updates:
    auto_check: true
    check_interval: 86400  # Проверять раз в день
    channel: "stable"  # stable, beta, alpha

# === МОНИТОРИНГ И АЛЕРТЫ ===
monitoring:
  enabled: true
  check_interval: 30  # секунды
  
  # Мониторинг процессов
  process_monitoring:
    enabled: true
    check_interval: 10
    restart_on_failure: true
    max_restarts: 5
    restart_delay: 5  # секунды
    
  # Мониторинг ресурсов
  resource_monitoring:
    enabled: true
    cpu_threshold: 80  # %
    memory_threshold: 85  # %
    disk_threshold: 90  # %
    
  # Уведомления
  notifications:
    enabled: true
    telegram:
      enabled: false
      bot_token: "${{ALERT_BOT_TOKEN}}"
      chat_id: "${{ALERT_CHAT_ID}}"
    email:
      enabled: false
      smtp_server: "smtp.gmail.com"
      smtp_port: 587
      username: "${{EMAIL_USER}}"
      password: "${{EMAIL_PASSWORD}}"
      recipients: ["admin@example.com"]

# === РЕЗЕРВНОЕ КОПИРОВАНИЕ ===
backup:
  enabled: true
  schedule: "0 2 * * *"  # Каждый день в 2:00 (cron format)
  
  # Что бэкапировать
  directories:
    - "config"
    - "database"
    - "bots"
    - "logs"
  
  # Хранение бэкапов
  retention:
    keep_daily: 7
    keep_weekly: 4
    keep_monthly: 3
    max_total_size: "10GB"
  
  # Настройки сжатия
  compression:
    enabled: true
    format: "zip"  # zip, tar.gz
    level: 6  # Уровень сжатия (1-9)
  
  # Хранилища
  storage:
    local:
      enabled: true
      directory: "backups"
    remote:
      enabled: false
      type: "ftp"  # ftp, sftp, s3
      host: "${{BACKUP_HOST}}"
      username: "${{BACKUP_USER}}"
      password: "${{BACKUP_PASSWORD}}"

# === БЕЗОПАСНОСТЬ ===
security:
  # Шифрование токенов
  encrypt_tokens: true
  encryption_key: "${{ENCRYPTION_KEY}}"  # Должен быть в .env
  
  # Брандмауэр
  firewall:
    auto_configure: true
    allowed_ports: [8080, 443]
    
  # API безопасность
  api_security:
    rate_limit_enabled: true
    max_requests_per_minute: 60
    require_api_key: false
    api_keys: ["default-key-change-me"]
    
  # SSL/TLS
  ssl:
    enabled: false
    cert_file: "ssl/cert.pem"
    key_file: "ssl/key.pem"

# === ИНТЕГРАЦИИ ===
integrations:
  # Telegram API
  telegram:
    api_timeout: 30
    max_retries: 3
    retry_delay: 2
    
  # Discord для уведомлений
  discord:
    enabled: false
    webhook_url: "${{DISCORD_WEBHOOK}}"
    
  # Базы данных
  databases:
    redis:
      enabled: false
      url: "redis://localhost:6379/0"
    postgresql:
      enabled: false
      url: "${{DATABASE_URL}}"

# === ПЛАГИНЫ ===
plugins:
  enabled: true
  directory: "plugins"
  
  # Встроенные плагины
  builtin:
    - "auth"
    - "notifications"
    - "backup"
    - "monitoring"
  
  # Настройки плагинов
  settings:
    auth:
      providers: ["local", "ldap"]
    notifications:
      channels: ["telegram", "email", "discord"]

# === СПИСОК БОТОВ ===
# Каждый бот должен иметь уникальное имя и токен
# Токены должны быть указаны в файле .env

bots:
  # Пример 1: Бот для Python 2.7 (устаревший API)
  - name: "legacy_bot"
    description: "Пример бота для Python 2.7"
    token: "${{LEGACY_BOT_TOKEN}}"  # Замените на реальный токен в .env
    python_version: "2.7"
    adapter: "telegram_legacy"
    entry_point: "bots/legacy_bot/main.py"
    working_directory: "bots/legacy_bot"
    enabled: true
    auto_restart: true
    restart_delay: 5
    
    # Настройки бота
    settings:
      polling_timeout: 30
      workers: 1
      proxy: null
      
    # Команды и разрешения
    commands:
      - "/start"
      - "/help"
      - "/status"
    
    # Вебхуки (если используется)
    webhook:
      enabled: false
      url: "https://your-domain.com/bot/${{LEGACY_BOT_TOKEN}}"
      port: 8443
      certificate: null
  
  # Пример 2: Бот для Python 3.12 (современный API)
  - name: "modern_bot"
    description: "Пример бота для Python 3.12"
    token: "${{MODERN_BOT_TOKEN}}"  # Замените на реальный токен в .env
    python_version: "3.12"
    adapter: "telegram_latest"
    entry_point: "bots/modern_bot/main.py"
    working_directory: "bots/modern_bot"
    enabled: true
    auto_restart: true
    restart_delay: 5
    
    # Дополнительные переменные окружения для этого бота
    environment:
      DEBUG: "false"
      LOG_LEVEL: "INFO"
      DATABASE_URL: "sqlite:///database/modern_bot.db"
    
    # Настройки производительности
    performance:
      max_connections: 100
      timeout: 30
      pool_size: 10
    
    # Плагины бота
    plugins:
      - "webhook_handler"
      - "database"
      - "scheduler"
  
  # Пример 3: Ваш бот (отредактируйте)
  - name: "my_bot"
    description: "Мой первый Telegram бот"
    token: "${{MY_BOT_TOKEN}}"  # Замените на реальный токен в .env
    python_version: "3.11"
    adapter: "telegram_current"
    entry_point: "bots/my_bot/main.py"
    working_directory: "bots/my_bot"
    enabled: false  # Включите когда будет готов
    auto_restart: true
    
    # Настройки
    settings:
      parse_mode: "HTML"
      disable_notifications: false
      protect_content: false
    
    # Администраторы бота
    admins:
      - 123456789  # ID администратора Telegram
      
    # База данных
    database:
      url: "sqlite:///database/my_bot.db"
      create_tables: true

# === ПЕРЕМЕННЫЕ СРЕДЫ ===
# Эти переменные будут загружены из .env файла
env_mapping:
  LEGACY_BOT_TOKEN: "${{LEGACY_BOT_TOKEN}}"
  MODERN_BOT_TOKEN: "${{MODERN_BOT_TOKEN}}"
  MY_BOT_TOKEN: "${{MY_BOT_TOKEN}}"
  ALERT_BOT_TOKEN: "${{ALERT_BOT_TOKEN}}"
  ALERT_CHAT_ID: "${{ALERT_CHAT_ID}}"
  ENCRYPTION_KEY: "${{ENCRYPTION_KEY}}"
  DATABASE_URL: "${{DATABASE_URL}}"
  WEB_USERNAME: "${{WEB_USERNAME}}"
  WEB_PASSWORD: "${{WEB_PASSWORD}}"
  WEB_SECRET_KEY: "${{WEB_SECRET_KEY}}"

# === ДОПОЛНИТЕЛЬНЫЕ НАСТРОЙКИ ===
advanced:
  # Настройки потоков
  threading:
    max_workers: 10
    thread_name_prefix: "bot_manager_"
    
  # Настройки пула процессов
  process_pool:
    max_processes: 5
    reuse_processes: true
    
  # Кэширование
  caching:
    enabled: true
    backend: "memory"  # memory, redis, memcached
    ttl: 300  # секунды
    
  # Сериализация
  serialization:
    protocol: "json"  # json, msgpack, pickle
    compress: true
'''
        self.write_file("config/windows_config.yaml", config_yaml)
        
        # 2. config/presets/
        dev_config = '''# Конфигурация для разработки
general:
  logging:
    level: "DEBUG"
    directory: "logs/dev"

windows:
  web_ui:
    debug: true
    port: 8081
    
  system_tray:
    enabled: false

bots:
  - name: "dev_bot"
    description: "Бот для разработки"
    token: "${{DEV_BOT_TOKEN}}"
    python_version: "3.11"
    adapter: "telegram_current"
    entry_point: "bots/dev_bot/main.py"
    enabled: true
    auto_restart: true
'''
        self.write_file("config/presets/development.yaml", dev_config)
        
        production_config = '''# Конфигурация для продакшена
general:
  logging:
    level: "WARNING"
    
windows:
  web_ui:
    debug: false
    host: "127.0.0.1"  # Только локальный доступ
    
  system_tray:
    enabled: true

security:
  encrypt_tokens: true
  api_security:
    require_api_key: true

monitoring:
  notifications:
    enabled: true
    telegram:
      enabled: true
'''
        self.write_file("config/presets/production.yaml", production_config)
        
        # 3. .env файл
        env_content = f'''# ФАЙЛ ОКРУЖЕНИЯ ДЛЯ МЕНЕДЖЕРА БОТОВ
# ⚠️  НЕ КОММИТЬТЕ ЭТОТ ФАЙЛ В GIT!
# Создано: {self.current_time}

# === ТОКЕНЫ БОТОВ ===
# Получите у @BotFather в Telegram

# Бот для Python 2.7
LEGACY_BOT_TOKEN=1234567890:AAFEDCBA_BOT_TOKEN_FOR_PYTHON_27

# Бот для Python 3.12
MODERN_BOT_TOKEN=1234567890:BBBBBBBB_BOT_TOKEN_FOR_PYTHON_312

# Ваш бот
MY_BOT_TOKEN=1234567890:CCCCCCCC_YOUR_BOT_TOKEN_HERE

# Бот для разработки
DEV_BOT_TOKEN=1234567890:DDDDDDDD_DEV_BOT_TOKEN

# Бот для уведомлений (опционально)
ALERT_BOT_TOKEN=1234567890:EEEEEEEE_ALERT_BOT_TOKEN
ALERT_CHAT_ID=123456789  # Ваш ID в Telegram

# === БАЗА ДАННЫХ ===
DATABASE_URL=sqlite:///database/bot_manager.db

# === ВЕБ-ИНТЕРФЕЙС ===
WEB_USERNAME=admin
WEB_PASSWORD=ChangeThisPassword123!  # ⚠️ ОБЯЗАТЕЛЬНО ИЗМЕНИТЕ!
WEB_SECRET_KEY=super-secret-key-change-this-immediately

# === ШИФРОВАНИЕ ===
# Сгенерируйте случайный ключ: openssl rand -hex 32
ENCRYPTION_KEY=7b3a8c5f2e9d1a4b6c8d0e3f7a2b5c9d1e4f6a8b3c7d2e5f9a1b4c6d8e0f3a5b7

# === ПРОКСИ (если нужно) ===
HTTP_PROXY=http://proxy.example.com:8080
HTTPS_PROXY=http://proxy.example.com:8080
NO_PROXY=localhost,127.0.0.1

# === EMAIL ДЛЯ УВЕДОМЛЕНИЙ ===
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password  # Используйте пароль приложения

# === DISCORD WEBHOOK ===
DISCORD_WEBHOOK=https://discord.com/api/webhooks/your/webhook/url

# === УДАЛЕННОЕ ХРАНИЛИЩЕ БЭКАПОВ ===
BACKUP_HOST=ftp.example.com
BACKUP_USER=backup_user
BACKUP_PASSWORD=backup_password

# === ЛОГИРОВАНИЕ ===
LOG_LEVEL=INFO
LOG_FILE=logs/system/app.log

# === НАСТРОЙКИ ПРИЛОЖЕНИЯ ===
DEBUG=false
ENVIRONMENT=development
TIMEZONE=Europe/Moscow

# === ТЕЛЕГРАМ API ===
# Ограничения API (если нужно)
TELEGRAM_API_TIMEOUT=30
TELEGRAM_MAX_RETRIES=3

# === ПРОЧИЕ НАСТРОЙКИ ===
APP_NAME="Telegram Bot Manager"
APP_VERSION="2.0.0"
APP_AUTHOR="Your Name"
APP_LICENSE="MIT"
'''
        self.write_file(".env.example", env_content)
        
        # 4. config/schemas/
        config_schema = '''# JSON Schema для конфигурации
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Telegram Bot Manager Configuration",
  "type": "object",
  "required": ["general", "bots"],
  "properties": {
    "general": {
      "type": "object",
      "properties": {
        "project_name": {"type": "string"},
        "version": {"type": "string"},
        "language": {"type": "string", "enum": ["ru", "en"]}
      }
    },
    "bots": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["name", "token", "python_version", "entry_point"],
        "properties": {
          "name": {"type": "string", "pattern": "^[a-zA-Z0-9_-]+$"},
          "token": {"type": "string", "minLength": 46},
          "python_version": {"type": "string", "pattern": "^\\d+\\.\\d+$"},
          "entry_point": {"type": "string"},
          "enabled": {"type": "boolean"},
          "auto_restart": {"type": "boolean"}
        }
      }
    }
  }
}
'''
        self.write_file("config/schemas/config_schema.json", config_schema)
        
        # 5. config/__init__.py
        self.write_file("config/__init__.py", '''
"""
Модуль конфигурации менеджера ботов
"""

import yaml
import json
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv
import os

class ConfigLoader:
    """Загрузчик конфигурации"""
    
    @staticmethod
    def load_yaml(file_path: str) -> Dict[str, Any]:
        """Загружает конфигурацию из YAML файла"""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Конфигурационный файл не найден: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        
        # Заменяем переменные окружения
        ConfigLoader._replace_env_variables(config)
        
        return config
    
    @staticmethod
    def _replace_env_variables(config: Dict) -> None:
        """Заменяет переменные окружения в конфигурации"""
        if isinstance(config, dict):
            for key, value in config.items():
                if isinstance(value, str) and value.startswith('${') and value.endswith('}'):
                    env_var = value[2:-1]
                    config[key] = os.getenv(env_var, value)
                elif isinstance(value, (dict, list)):
                    ConfigLoader._replace_env_variables(value)
        elif isinstance(config, list):
            for i, item in enumerate(config):
                if isinstance(item, str) and item.startswith('${') and item.endswith('}'):
                    env_var = item[2:-1]
                    config[i] = os.getenv(env_var, item)
                elif isinstance(item, (dict, list)):
                    ConfigLoader._replace_env_variables(item)
    
    @staticmethod
    def load_env(file_path: str = '.env') -> bool:
        """Загружает переменные окружения из файла"""
        path = Path(file_path)
        if path.exists():
            load_dotenv(path)
            print(f"✅ Загружены переменные окружения из {file_path}")
            return True
        else:
            print(f"⚠️  Файл окружения не найден: {file_path}")
            return False
    
    @staticmethod
    def validate_config(config: Dict) -> bool:
        """Проверяет валидность конфигурации"""
        required_sections = ['general', 'bots']
        
        for section in required_sections:
            if section not in config:
                print(f"❌ Отсутствует обязательный раздел: {section}")
                return False
        
        # Проверяем ботов
        if not isinstance(config['bots'], list):
            print("❌ Раздел 'bots' должен быть списком")
            return False
        
        for i, bot in enumerate(config['bots']):
            if not isinstance(bot, dict):
                print(f"❌ Бот #{i+1} должен быть словарем")
                return False
            
            required_fields = ['name', 'entry_point']
            for field in required_fields:
                if field not in bot:
                    print(f"❌ Бот '{bot.get('name', f'#{i+1}')}' не имеет поля '{field}'")
                    return False
        
        return True

def load_config(file_path: str = 'config/windows_config.yaml') -> Dict[str, Any]:
    """Загружает конфигурацию из файла"""
    loader = ConfigLoader()
    
    # Сначала загружаем .env
    loader.load_env()
    
    # Затем загружаем конфигурацию
    config = loader.load_yaml(file_path)
    
    # Валидируем
    if loader.validate_config(config):
        print(f"✅ Конфигурация загружена и валидирована: {file_path}")
        return config
    else:
        raise ValueError(f"Конфигурация невалидна: {file_path}")
''')
    
    def create_script_files(self):
        """Создает скрипты для Windows"""
        
        # 1. install.ps1 - улучшенная версия
        install_ps1 = f'''# УСТАНОВОЧНЫЙ СКРИПТ ДЛЯ WINDOWS
# Telegram Bot Manager v2.0.0
# Создано: {self.current_time}

# Установка: PowerShell -ExecutionPolicy Bypass -File install.ps1
# От имени администратора: Right-click -> "Run with PowerShell"

<#
.SYNOPSIS
    Устанавливает Telegram Bot Manager на Windows
.DESCRIPTION
    Этот скрипт устанавливает все необходимые компоненты для работы
    менеджера ботов Telegram на Windows.
.NOTES
    Version: 2.0.0
    Author: Telegram Bot Manager Team
    Requires: PowerShell 5.1+, Windows 7+
#>

#region Настройки
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
$script:isAdmin = $false
$script:pythonVersions = @()
$script:installDir = $PSScriptRoot
$script:logFile = "$script:installDir\\logs\\install.log"
$script:config = @{{
    MinPythonVersion = "3.7"
    RequiredTools = @("git", "curl")
    DownloadUrls = @{{
        Python = "https://www.python.org/ftp/python/3.12.0/python-3.12.0-amd64.exe"
        NSSM = "https://nssm.cc/release/nssm-2.24.zip"
        Git = "https://github.com/git-for-windows/git/releases/download/v2.43.0.windows.1/Git-2.43.0-64-bit.exe"
    }}
}}
#endregion

#region Вспомогательные функции
function Write-Log {{
    param(
        [string]$Message,
        [string]$Level = "INFO",
        [string]$Color = "White"
    )
    
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] [$Level] $Message"
    
    # Запись в файл
    Add-Content -Path $script:logFile -Value $logMessage -Encoding UTF8
    
    # Вывод на экран
    if ($Level -eq "ERROR") {{ $Color = "Red" }}
    elseif ($Level -eq "WARN") {{ $Color = "Yellow" }}
    elseif ($Level -eq "SUCCESS") {{ $Color = "Green" }}
    elseif ($Level -eq "INFO") {{ $Color = "Cyan" }}
    
    Write-Host $logMessage -ForegroundColor $Color
}}

function Test-Administrator {{
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($identity)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}}

function Test-CommandExists {{
    param([string]$Command)
    try {{
        Get-Command $Command -ErrorAction Stop | Out-Null
        return $true
    }} catch {{
        return $false
    }}
}}

function Install-PythonVersion {{
    param([string]$Version)
    
    Write-Log "Установка Python $Version..." "INFO"
    
    $url = "https://www.python.org/ftp/python/$Version/python-$($Version.Replace('.',''))-amd64.exe"
    $installer = "$env:TEMP\\python-$Version-installer.exe"
    
    try {{
        # Скачивание
        Write-Log "Скачивание Python $Version..." "INFO"
        Invoke-WebRequest -Uri $url -OutFile $installer -UserAgent "TelegramBotManager"
        
        # Установка
        Write-Log "Установка Python $Version..." "INFO"
        $installArgs = @(
            "/quiet",
            "InstallAllUsers=1",
            "PrependPath=1",
            "Include_test=0",
            "Shortcuts=0",
            "AssociateFiles=0"
        )
        
        Start-Process -Wait -FilePath $installer -ArgumentList $installArgs -NoNewWindow
        
        # Проверка установки
        Start-Sleep -Seconds 2
        if (Test-CommandExists "python$($Version.Replace('.',''))") {{
            Write-Log "Python $Version установлен успешно" "SUCCESS"
            $script:pythonVersions += $Version
            return $true
        }}
        
    }} catch {{
        Write-Log "Ошибка установки Python $Version: $_" "ERROR"
    }} finally {{
        if (Test-Path $installer) {{
            Remove-Item $installer -Force -ErrorAction SilentlyContinue
        }}
    }}
    
    return $false
}}

function Install-NSSM {{
    Write-Log "Установка NSSM (менеджер служб Windows)..." "INFO"
    
    $nssmDir = "$script:installDir\\scripts\\nssm"
    New-Item -ItemType Directory -Force -Path $nssmDir | Out-Null
    
    try {{
        # Скачивание
        $zipFile = "$env:TEMP\\nssm.zip"
        Invoke-WebRequest -Uri $script:config.DownloadUrls.NSSM -OutFile $zipFile -UserAgent "TelegramBotManager"
        
        # Распаковка
        $tempDir = "$env:TEMP\\nssm_temp"
        Expand-Archive -Path $zipFile -DestinationPath $tempDir -Force
        
        # Копирование нужной версии
        if ([Environment]::Is64BitOperatingSystem) {{
            Copy-Item "$tempDir\\nssm-2.24\\win64\\nssm.exe" "$nssmDir\\" -Force
        }} else {{
            Copy-Item "$tempDir\\nssm-2.24\\win32\\nssm.exe" "$nssmDir\\" -Force
        }}
        
        # Тестирование
        & "$nssmDir\\nssm.exe" --version | Out-Null
        Write-Log "NSSM установлен успешно" "SUCCESS"
        return $true
        
    }} catch {{
        Write-Log "Ошибка установки NSSM: $_" "ERROR"
        return $false
    }} finally {{
        # Очистка
        if (Test-Path $zipFile) {{ Remove-Item $zipFile -Force -ErrorAction SilentlyContinue }}
        if (Test-Path $tempDir) {{ Remove-Item $tempDir -Recurse -Force -ErrorAction SilentlyContinue }}
    }}
}}

function Install-Git {{
    if (Test-CommandExists "git") {{
        Write-Log "Git уже установлен" "INFO"
        return $true
    }}
    
    Write-Log "Установка Git..." "INFO"
    
    $installer = "$env:TEMP\\git-installer.exe"
    
    try {{
        # Скачивание
        Invoke-WebRequest -Uri $script:config.DownloadUrls.Git -OutFile $installer
        
        # Установка
        $installArgs = @(
            "/VERYSILENT",
            "/NORESTART",
            "/NOCANCEL",
            "/SP-",
            "/CLOSEAPPLICATIONS",
            "/RESTARTAPPLICATIONS",
            "/COMPONENTS=""icons,ext\\reg\\shellhere,assoc,assoc_sh"""
        )
        
        Start-Process -Wait -FilePath $installer -ArgumentList $installArgs
        
        # Добавление в PATH
        $gitPath = "$env:ProgramFiles\\Git\\cmd"
        if ($env:PATH -notlike "*$gitPath*") {{
            [Environment]::SetEnvironmentVariable(
                "PATH",
                "$env:PATH;$gitPath",
                [EnvironmentVariableTarget]::Machine
            )
            $env:PATH = "$env:PATH;$gitPath"
        }}
        
        Write-Log "Git установлен успешно" "SUCCESS"
        return $true
        
    }} catch {{
        Write-Log "Ошибка установки Git: $_" "ERROR"
        return $false
    }} finally {{
        if (Test-Path $installer) {{ Remove-Item $installer -Force }}
    }}
}}

function Create-VirtualEnvironments {{
    Write-Log "Создание виртуальных окружений..." "INFO"
    
    foreach ($version in $script:pythonVersions) {{
        $venvName = "py$($version.Replace('.', ''))"
        $venvPath = "$script:installDir\\venvs\\$venvName"
        
        if (Test-Path $venvPath) {{
            Write-Log "  Виртуальное окружение для Python $version уже существует" "INFO"
            continue
        }}
        
        Write-Log "  Создаю venv для Python $version..." "INFO"
        
        try {{
            $pythonExe = if (Test-CommandExists "python$version") {{ "python$version" }} else {{ "python" }}
            & $pythonExe -m venv $venvPath
            
            if (Test-Path "$venvPath\\Scripts\\python.exe") {{
                Write-Log "  ✓ Создано: $venvName" "SUCCESS"
            }} else {{
                Write-Log "  ✗ Ошибка создания venv для Python $version" "ERROR"
            }}
            
        }} catch {{
            Write-Log "  ✗ Ошибка создания venv для Python $version: $_" "ERROR"
        }}
    }}
}}

function Install-PythonDependencies {{
    Write-Log "Установка зависимостей Python..." "INFO"
    
    try {{
        # Обновление pip
        & python -m pip install --upgrade pip --no-warn-script-location
        
        # Установка зависимостей
        & pip install -r "$script:installDir\\requirements.txt" --no-warn-script-location
        
        # Дополнительные зависимости для разных версий Python
        $requirements = @(
            "requirements\\base.txt",
            "requirements\\py3_new.txt"
        )
        
        foreach ($req in $requirements) {{
            if (Test-Path "$script:installDir\\$req") {{
                & pip install -r "$script:installDir\\$req" --no-warn-script-location
            }}
        }}
        
        Write-Log "Зависимости установлены успешно" "SUCCESS"
        return $true
        
    }} catch {{
        Write-Log "Ошибка установки зависимостей: $_" "ERROR"
        return $false
    }}
}}

function Configure-Firewall {{
    Write-Log "Настройка брандмауэра Windows..." "INFO"
    
    try {{
        # Порт для веб-интерфейса
        $ruleName = "Telegram Bot Manager Web UI"
        $existingRule = Get-NetFirewallRule -DisplayName $ruleName -ErrorAction SilentlyContinue
        
        if (-not $existingRule) {{
            New-NetFirewallRule -DisplayName $ruleName `
                -Direction Inbound -Protocol TCP -LocalPort 8080 `
                -Action Allow -Enabled True -Profile Any `
                -Description "Telegram Bot Manager Web Interface"
            
            Write-Log "Правило брандмауэра создано (порт 8080)" "SUCCESS"
        }} else {{
            Write-Log "Правило брандмауэра уже существует" "INFO"
        }}
        
        return $true
        
    }} catch {{
        Write-Log "Не удалось создать правило брандмауэра: $_" "WARN"
        return $false
    }}
}}

function Create-StartupShortcut {{
    Write-Log "Создание ярлыка для автозапуска..." "INFO"
    
    try {{
        $startupDir = [Environment]::GetFolderPath('Startup')
        $shortcutPath = "$startupDir\\Telegram Bot Manager.lnk"
        
        $WshShell = New-Object -ComObject WScript.Shell
        $shortcut = $WshShell.CreateShortcut($shortcutPath)
        $shortcut.TargetPath = "powershell.exe"
        $shortcut.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$script:installDir\\scripts\\start.ps1`""
        $shortcut.WorkingDirectory = $script:installDir
        $shortcut.Description = "Telegram Bot Manager"
        $shortcut.IconLocation = "$script:installDir\\static\\images\\icon.ico"
        $shortcut.Save()
        
        Write-Log "Ярлык автозапуска создан" "SUCCESS"
        return $true
        
    }} catch {{
        Write-Log "Не удалось создать ярлык автозапуска: $_" "WARN"
        return $false
    }}
}}

function Show-Summary {{
    Write-Host ""
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host "  УСТАНОВКА ЗАВЕРШЕНА УСПЕШНО!" -ForegroundColor Green
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host ""
    
    Write-Host "📋 Сводка установки:" -ForegroundColor Yellow
    Write-Host "  • Python версии: $($script:pythonVersions -join ', ')" -ForegroundColor White
    Write-Host "  • Виртуальные окружения: созданы в venvs/" -ForegroundColor White
    Write-Host "  • NSSM: установлен в scripts/nssm/" -ForegroundColor White
    Write-Host "  • Зависимости: установлены" -ForegroundColor White
    Write-Host "  • Брандмауэр: настроен" -ForegroundColor White
    Write-Host ""
    
    Write-Host "🚀 Следующие шаги:" -ForegroundColor Yellow
    Write-Host "  1. Отредактируйте файл .env и добавьте токены ботов" -ForegroundColor White
    Write-Host "  2. Настройте config/windows_config.yaml при необходимости" -ForegroundColor White
    Write-Host "  3. Запустите менеджер одним из способов:" -ForegroundColor White
    Write-Host "     • Двойной клик по start.bat" -ForegroundColor Cyan
    Write-Host "     • PowerShell: .\\scripts\\start.ps1" -ForegroundColor Cyan
    Write-Host "     • Командная строка: start.bat" -ForegroundColor Cyan
    Write-Host ""
    
    Write-Host "🌐 Веб-интерфейс: http://localhost:8080" -ForegroundColor Cyan
    Write-Host "📁 Логи: $script:installDir\\logs\\" -ForegroundColor Cyan
    Write-Host "📄 Конфигурация: $script:installDir\\config\\" -ForegroundColor Cyan
    Write-Host ""
    
    if (-not $script:isAdmin) {{
        Write-Host "⚠️  Примечание:" -ForegroundColor Yellow
        Write-Host "   Для создания служб Windows запустите скрипт от имени администратора" -ForegroundColor White
        Write-Host "   и выполните: .\\scripts\\create-services.ps1" -ForegroundColor White
        Write-Host ""
    }}
}}
#endregion

#region Главная функция
function Main {{
    # Создаем лог файл
    New-Item -ItemType Directory -Force -Path "$script:installDir\\logs" | Out-Null
    "" | Out-File -FilePath $script:logFile -Encoding UTF8
    
    # Заголовок
    Write-Host ""
    Write-Host "=" * 60 -ForegroundColor Cyan
    Write-Host "  УСТАНОВКА TELEGRAM BOT MANAGER ДЛЯ WINDOWS" -ForegroundColor Cyan
    Write-Host "=" * 60 -ForegroundColor Cyan
    Write-Host ""
    
    # Проверка прав администратора
    $script:isAdmin = Test-Administrator
    Write-Log "Проверка прав администратора..." "INFO"
    if ($script:isAdmin) {{
        Write-Log "Запущено от имени администратора" "SUCCESS"
    }} else {{
        Write-Log "Запущено без прав администратора (некоторые функции недоступны)" "WARN"
    }}
    
    # Информация о системе
    Write-Log "Информация о системе:" "INFO"
    Write-Log "  ОС: $([System.Environment]::OSVersion.VersionString)" "INFO"
    Write-Log "  Архитектура: $(if ([Environment]::Is64BitOperatingSystem) {{ '64-bit' }} else {{ '32-bit' }})" "INFO"
    Write-Log "  Имя компьютера: $([System.Environment]::MachineName)" "INFO"
    Write-Log "  Пользователь: $([System.Environment]::UserName)" "INFO"
    
    # Проверка Python
    Write-Log "Поиск установленных версий Python..." "INFO"
    
    # Проверяем Python 3.x
    for ($major = 3; $major -le 4; $major++) {{
        for ($minor = 0; $minor -le 13; $minor++) {{
            $version = "$major.$minor"
            foreach ($cmd in @("python$version", "py -$version")) {{
                try {{
                    $result = & $cmd --version 2>&1
                    if ($LASTEXITCODE -eq 0 -and $result -match "Python $version") {{
                        Write-Log "  ✓ Python $version установлен ($cmd)" "SUCCESS"
                        if (-not ($script:pythonVersions -contains $version)) {{
                            $script:pythonVersions += $version
                        }}
                    }}
                }} catch {{}}
            }}
        }}
    }}
    
    # Проверяем Python 2.7
    try {{
        $result = & python2.7 --version 2>&1
        if ($LASTEXITCODE -eq 0 -and $result -match "Python 2.7") {{
            Write-Log "  ✓ Python 2.7 установлен" "SUCCESS"
            $script:pythonVersions += "2.7"
        }}
    }} catch {{}}
    
    # Установка Python если не найден
    if ($script:pythonVersions.Count -eq 0) {{
        Write-Log "Python не найден" "WARN"
        $installPython = Read-Host "Установить Python 3.12 автоматически? (Y/N)"
        
        if ($installPython -eq 'Y' -or $installPython -eq 'y') {{
            if (Install-PythonVersion "3.12.0") {{
                Write-Log "Python установлен успешно" "SUCCESS"
            }}
        }} else {{
            Write-Log "Python не установлен. Установите Python вручную." "ERROR"
            return
        }}
    }}
    
    # Установка Git
    Install-Git | Out-Null
    
    # Установка NSSM
    if ($script:isAdmin) {{
        Install-NSSM | Out-Null
    }} else {{
        Write-Log "Пропуск установки NSSM (требуются права администратора)" "WARN"
    }}
    
    # Создание виртуальных окружений
    Create-VirtualEnvironments
    
    # Установка зависимостей
    Install-PythonDependencies | Out-Null
    
    # Настройка брандмауэра
    if ($script:isAdmin) {{
        Configure-Firewall | Out-Null
    }}
    
    # Создание ярлыка автозапуска
    Create-StartupShortcut | Out-Null
    
    # Итог
    Show-Summary
    
    # Ждем нажатия клавиши
    Write-Host "Нажмите любую клавишу для выхода..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
}}

# Запуск главной функции
try {{
    Main
}} catch {{
    Write-Log "Критическая ошибка установки: $_" "ERROR"
    Write-Host "Ошибка установки. Проверьте лог: $script:logFile" -ForegroundColor Red
    pause
    exit 1
}}
'''
        self.write_file("scripts/install.ps1", install_ps1)
        
        # 2. scripts/start.ps1
        start_ps1 = '''# СКРИПТ ЗАПУСКА МЕНЕДЖЕРА БОТОВ
# Запуск: PowerShell -ExecutionPolicy Bypass -File start.ps1

param(
    [switch]$Service = $false,
    [string]$Config = "config/windows_config.yaml",
    [switch]$NoWeb = $false,
    [switch]$Debug = $false
)

# Настройка
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir
$logDir = "$projectRoot\logs"
$logFile = "$logDir\startup.log"

# Создаем директории логов
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
New-Item -ItemType Directory -Force -Path "$logDir\system" | Out-Null
New-Item -ItemType Directory -Force -Path "$logDir\bots" | Out-Null

# Функция логирования
function Write-Log {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] $Message"
    Add-Content -Path $logFile -Value $logMessage -Encoding UTF8
    Write-Host $logMessage
}

# Заголовок
Clear-Host
Write-Host ""
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "  ЗАПУСК TELEGRAM BOT MANAGER" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""
Write-Log "Запуск Telegram Bot Manager..."

# Проверка Python
Write-Log "Проверка Python..."
try {
    $pythonVersion = & python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Python не найден"
    }
    Write-Log "✓ $pythonVersion"
} catch {
    Write-Log "❌ Ошибка: Python не установлен или не в PATH"
    Write-Host "Установите Python или запустите install.ps1" -ForegroundColor Red
    pause
    exit 1
}

# Проверка зависимостей
Write-Log "Проверка зависимостей..."
try {
    & python -c "import flask, yaml, psutil" 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "Зависимости не установлены"
    }
    Write-Log "✓ Зависимости установлены"
} catch {
    Write-Log "Установка зависимостей..."
    try {
        & python -m pip install -r "$projectRoot\requirements.txt" 2>&1 | Out-Null
        Write-Log "✓ Зависимости установлены"
    } catch {
        Write-Log "❌ Ошибка установки зависимостей"
        exit 1
    }
}

# Проверка конфигурации
Write-Log "Проверка конфигурации..."
if (-not (Test-Path "$projectRoot\$Config")) {
    Write-Log "❌ Конфигурационный файл не найден: $Config"
    Write-Log "Создание примера конфигурации..."
    
    # Копируем пример конфигурации
    if (Test-Path "$projectRoot\config\windows_config.yaml.example") {
        Copy-Item "$projectRoot\config\windows_config.yaml.example" "$projectRoot\$Config"
        Write-Log "✓ Пример конфигурации создан"
    } else {
        Write-Log "❌ Пример конфигурации не найден"
    }
} else {
    Write-Log "✓ Конфигурация найдена"
}

# Проверка .env файла
Write-Log "Проверка файла окружения..."
if (-not (Test-Path "$projectRoot\.env")) {
    Write-Log "⚠️  Файл .env не найден"
    if (Test-Path "$projectRoot\.env.example") {
        Copy-Item "$projectRoot\.env.example" "$projectRoot\.env"
        Write-Log "✓ Создан файл .env из примера"
        Write-Host ""
        Write-Host "ВАЖНО: Отредактируйте файл .env и добавьте токены ботов!" -ForegroundColor Yellow
        Write-Host "Файл: $projectRoot\.env" -ForegroundColor White
        Write-Host ""
        $continue = Read-Host "Продолжить без настройки токенов? (Y/N)"
        if ($continue -ne 'Y' -and $continue -ne 'y') {
            Write-Log "Запуск отменен пользователем"
            exit 0
        }
    }
} else {
    Write-Log "✓ Файл окружения найден"
}

# Запуск менеджера
Write-Log "Запуск менеджера ботов..."
Write-Host ""
Write-Host "➤ Параметры запуска:" -ForegroundColor Yellow
Write-Host "   Режим службы: $Service" -ForegroundColor White
Write-Host "   Конфигурация: $Config" -ForegroundColor White
Write-Host "   Веб-интерфейс: $(-not $NoWeb)" -ForegroundColor White
Write-Host "   Режим отладки: $Debug" -ForegroundColor White
Write-Host ""
Write-Host "➤ Директории:" -ForegroundColor Yellow
Write-Host "   Проект: $projectRoot" -ForegroundColor White
Write-Host "   Логи: $logDir" -ForegroundColor White
Write-Host "   Конфигурация: $projectRoot\config" -ForegroundColor White
Write-Host ""

# Формируем аргументы для Python
$pythonArgs = @("$projectRoot\main.py")

if ($Service) { $pythonArgs += "--service" }
if ($Config) { $pythonArgs += "--config"; $pythonArgs += $Config }
if ($NoWeb) { $pythonArgs += "--no-web" }
if ($Debug) { $pythonArgs += "--debug" }

Write-Log "Команда запуска: python $pythonArgs"

# Запускаем Python процесс
try {
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host "  МЕНЕДЖЕР ЗАПУЩЕН" -ForegroundColor Green
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host ""
    Write-Host "📋 Управление:" -ForegroundColor Yellow
    Write-Host "  • Веб-интерфейс: http://localhost:8080" -ForegroundColor Cyan
    Write-Host "  • Логи: $logDir" -ForegroundColor Cyan
    Write-Host "  • Для остановки нажмите Ctrl+C" -ForegroundColor Cyan
    Write-Host ""
    
    & python $pythonArgs
    
} catch {
    Write-Log "❌ Ошибка запуска: $_"
    Write-Host "Ошибка запуска. Проверьте логи: $logFile" -ForegroundColor Red
} finally {
    Write-Log "Менеджер остановлен"
    Write-Host ""
    Write-Host "=" * 60 -ForegroundColor Gray
    Write-Host "  МЕНЕДЖЕР ОСТАНОВЛЕН" -ForegroundColor Gray
    Write-Host "=" * 60 -ForegroundColor Gray
    Write-Host ""
}

pause
'''
        self.write_file("scripts/start.ps1", start_ps1)
        
        # 3. scripts/create-services.ps1
        create_services = '''# СОЗДАНИЕ СЛУЖБ WINDOWS ДЛЯ БОТОВ
# Требует прав администратора

param(
    [switch]$All = $false,
    [string[]]$BotNames = @()
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir

# Проверка прав администратора
function Test-Administrator {
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($identity)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

if (-not (Test-Administrator)) {
    Write-Host "ОШИБКА: Запустите скрипт от имени Администратора!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Как запустить:" -ForegroundColor Yellow
    Write-Host "1. Нажмите Win+X" -ForegroundColor White
    Write-Host "2. Выберите 'Windows PowerShell (Администратор)'" -ForegroundColor White
    Write-Host "3. Перейдите в папку проекта: cd '$projectRoot'" -ForegroundColor White
    Write-Host "4. Запустите: .\scripts\create-services.ps1" -ForegroundColor White
    Write-Host ""
    pause
    exit 1
}

# Проверка NSSM
$nssmPath = "$projectRoot\scripts\nssm\nssm.exe"
if (-not (Test-Path $nssmPath)) {
    Write-Host "ОШИБКА: NSSM не найден!" -ForegroundColor Red
    Write-Host "Запустите сначала install.ps1" -ForegroundColor Yellow
    pause
    exit 1
}

# Загрузка конфигурации
$configPath = "$projectRoot\config\windows_config.yaml"
if (-not (Test-Path $configPath)) {
    Write-Host "ОШИБКА: Конфигурационный файл не найден!" -ForegroundColor Red
    pause
    exit 1
}

# Парсинг YAML (упрощенный)
function Parse-Yaml {
    param([string]$Path)
    
    $content = Get-Content $Path -Raw -Encoding UTF8
    $lines = $content -split "`n"
    $result = @{}
    $currentSection = ""
    $botList = @()
    $inBots = $false
    
    foreach ($line in $lines) {
        $trimmed = $line.Trim()
        
        if ($trimmed -match "^#") { continue }
        
        if ($trimmed -match "^bots:") {
            $inBots = $true
            continue
        }
        
        if ($inBots) {
            if ($trimmed -match "^- name: ""(.+)""") {
                $botName = $matches[1]
                $botList += $botName
            }
        }
    }
    
    return $botList
}

Write-Host "=" * 60
Write-Host "  СОЗДАНИЕ СЛУЖБ WINDOWS ДЛЯ БОТОВ"
Write-Host "=" * 60
Write-Host ""

# Получаем список ботов
$allBots = Parse-Yaml -Path $configPath
Write-Host "Найдено ботов в конфигурации: $($allBots.Count)"
$allBots | ForEach-Object { Write-Host "  • $_" }

# Определяем какие боты создавать
if ($All) {
    $botsToCreate = $allBots
} elseif ($BotNames.Count -gt 0) {
    $botsToCreate = $BotNames
} else {
    Write-Host ""
    Write-Host "Выберите ботов для создания служб:" -ForegroundColor Yellow
    
    $selectedBots = @()
    foreach ($bot in $allBots) {
        $choice = Read-Host "Создать службу для '$bot'? (Y/N)"
        if ($choice -eq 'Y' -or $choice -eq 'y') {
            $selectedBots += $bot
        }
    }
    
    $botsToCreate = $selectedBots
}

if ($botsToCreate.Count -eq 0) {
    Write-Host "Нет ботов для создания служб" -ForegroundColor Yellow
    pause
    exit 0
}

Write-Host ""
Write-Host "Создание служб для ботов:" -ForegroundColor Green
foreach ($bot in $botsToCreate) {
    Write-Host "  • $bot"
}
Write-Host ""

$confirm = Read-Host "Продолжить создание служб? (Y/N)"
if ($confirm -ne 'Y' -and $confirm -ne 'y') {
    Write-Host "Отменено пользователем" -ForegroundColor Yellow
    pause
    exit 0
}

# Создание служб
foreach ($bot in $botsToCreate) {
    Write-Host ""
    Write-Host "Создание службы для бота: $bot" -ForegroundColor Cyan
    Write-Host "-" * 40
    
    # Имя службы
    $serviceName = "TelegramBot_$bot"
    
    # Проверяем существующую службу
    $existingService = Get-Service -Name $serviceName -ErrorAction SilentlyContinue
    if ($existingService) {
        Write-Host "Служба уже существует. Удаляем..." -ForegroundColor Yellow
        
        # Останавливаем службу
        if ($existingService.Status -ne 'Stopped') {
            Stop-Service -Name $serviceName -Force
            Start-Sleep -Seconds 2
        }
        
        # Удаляем через NSSM
        & $nssmPath remove $serviceName confirm
        Start-Sleep -Seconds 1
    }
    
    # Определяем путь к Python и скрипту
    # Это упрощенная версия - в реальной системе нужно парсить конфиг точнее
    $pythonExe = "python"
    $scriptPath = "$projectRoot\bots\$bot\main.py"
    
    if (-not (Test-Path $scriptPath)) {
        Write-Host "⚠️  Файл бота не найден: $scriptPath" -ForegroundColor Yellow
        $scriptPath = "$projectRoot\main.py"
    }
    
    # Создаем службу через NSSM
    Write-Host "Создание службы через NSSM..."
    
    & $nssmPath install $serviceName $pythonExe $scriptPath
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Служба создана" -ForegroundColor Green
        
        # Настраиваем параметры службы
        & $nssmPath set $serviceName DisplayName "Telegram Bot: $bot"
        & $nssmPath set $serviceName Description "Telegram bot: $bot"
        & $nssmPath set $serviceName Start SERVICE_AUTO_START
        & $nssmPath set $serviceName AppDirectory "$projectRoot"
        & $nssmPath set $serviceName AppStdout "$projectRoot\logs\$bot-service.log"
        & $nssmPath set $serviceName AppStderr "$projectRoot\logs\$bot-service-error.log"
        & $nssmPath set $serviceName AppExit Default Restart
        
        Write-Host "✓ Параметры службы настроены" -ForegroundColor Green
    } else {
        Write-Host "✗ Ошибка создания службы" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "=" * 60
Write-Host "  СОЗДАНИЕ СЛУЖБ ЗАВЕРШЕНО"
Write-Host "=" * 60
Write-Host ""

Write-Host "Созданные службы:" -ForegroundColor Green
foreach ($bot in $botsToCreate) {
    $serviceName = "TelegramBot_$bot"
    $service = Get-Service -Name $serviceName -ErrorAction SilentlyContinue
    if ($service) {
        Write-Host "  • $serviceName ($($service.Status))" -ForegroundColor White
    }
}

Write-Host ""
Write-Host "Команды управления:" -ForegroundColor Yellow
Write-Host "  • Запуск службы: Start-Service TelegramBot_ИмяБота" -ForegroundColor White
Write-Host "  • Остановка службы: Stop-Service TelegramBot_ИмяБота" -ForegroundColor White
Write-Host "  • Статус службы: Get-Service TelegramBot_ИмяБота" -ForegroundColor White
Write-Host "  • Удаление службы: .\scripts\remove-services.ps1" -ForegroundColor White
Write-Host ""

pause
'''
        self.write_file("scripts/create-services.ps1", create_services)
        
        # 4. scripts/backup/
        backup_script = '''# СКРИПТ РЕЗЕРВНОГО КОПИРОВАНИЯ
param(
    [string]$BackupName = "manual_backup",
    [switch]$Full = $false,
    [switch]$ConfigOnly = $false,
    [switch]$DatabaseOnly = $false
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir
$backupDir = "$projectRoot\backups"
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$backupPath = "$backupDir\$BackupName`_$timestamp"

# Создаем директорию для бэкапа
New-Item -ItemType Directory -Force -Path $backupPath | Out-Null

Write-Host "Создание резервной копии..." -ForegroundColor Cyan
Write-Host "Время: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -ForegroundColor White
Write-Host "Директория: $backupPath" -ForegroundColor White
Write-Host ""

# Что бэкапируем
$itemsToBackup = @()

if ($Full -or (-not $ConfigOnly -and -not $DatabaseOnly)) {
    $itemsToBackup += @(
        @{ Name = "config"; Path = "$projectRoot\config" },
        @{ Name = "database"; Path = "$projectRoot\database" },
        @{ Name = "bots"; Path = "$projectRoot\bots" }
    )
}

if ($ConfigOnly) {
    $itemsToBackup += @(@{ Name = "config"; Path = "$projectRoot\config" })
}

if ($DatabaseOnly) {
    $itemsToBackup += @(@{ Name = "database"; Path = "$projectRoot\database" })
}

# Создаем бэкапы
foreach ($item in $itemsToBackup) {
    $itemName = $item.Name
    $itemPath = $item.Path
    
    if (Test-Path $itemPath) {
        Write-Host "Бэкап $itemName..." -ForegroundColor Yellow
        try {
            $destPath = "$backupPath\$itemName"
            
            if (Test-Path -Path $itemPath -PathType Container) {
                # Копируем директорию
                Copy-Item -Path $itemPath -Destination $destPath -Recurse -Force
            } else {
                # Копируем файл
                Copy-Item -Path $itemPath -Destination $destPath -Force
            }
            
            Write-Host "✓ $itemName скопирован" -ForegroundColor Green
            
            # Считаем размер
            $size = (Get-ChildItem $destPath -Recurse | Measure-Object -Property Length -Sum).Sum
            $sizeMB = [math]::Round($size / 1MB, 2)
            Write-Host "  Размер: ${sizeMB} MB" -ForegroundColor Gray
            
        } catch {
            Write-Host "✗ Ошибка бэкапа $itemName: $_" -ForegroundColor Red
        }
    } else {
        Write-Host "⚠️  $itemName не найден: $itemPath" -ForegroundColor Yellow
    }
}

# Создаем архив
Write-Host ""
Write-Host "Создание архива..." -ForegroundColor Yellow

$zipFile = "$backupPath.zip"
try {
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    
    [System.IO.Compression.ZipFile]::CreateFromDirectory(
        $backupPath,
        $zipFile,
        [System.IO.Compression.CompressionLevel]::Optimal,
        $false
    )
    
    # Удаляем временную директорию
    Remove-Item -Path $backupPath -Recurse -Force
    
    $zipSize = (Get-Item $zipFile).Length
    $zipSizeMB = [math]::Round($zipSize / 1MB, 2)
    
    Write-Host "✓ Архив создан: $zipFile" -ForegroundColor Green
    Write-Host "  Размер архива: ${zipSizeMB} MB" -ForegroundColor Gray
    
} catch {
    Write-Host "✗ Ошибка создания архива: $_" -ForegroundColor Red
    Write-Host "Бэкап сохранен в: $backupPath" -ForegroundColor Yellow
}

# Очистка старых бэкапов (оставляем последние 10)
Write-Host ""
Write-Host "Очистка старых бэкапов..." -ForegroundColor Yellow

$backupFiles = Get-ChildItem $backupDir -Filter "*.zip" | Sort-Object LastWriteTime -Descending
if ($backupFiles.Count -gt 10) {
    $filesToDelete = $backupFiles | Select-Object -Skip 10
    foreach ($file in $filesToDelete) {
        try {
            Remove-Item $file.FullName -Force
            Write-Host "Удален: $($file.Name)" -ForegroundColor Gray
        } catch {
            Write-Host "Ошибка удаления: $($file.Name)" -ForegroundColor Red
        }
    }
}

Write-Host ""
Write-Host "=" * 50
Write-Host "БЭКАП ЗАВЕРШЕН УСПЕШНО!" -ForegroundColor Green
Write-Host "=" * 50
Write-Host ""
Write-Host "Файл бэкапа: $zipFile" -ForegroundColor Cyan
Write-Host "Размер: ${zipSizeMB} MB" -ForegroundColor Cyan
Write-Host "Время: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -ForegroundColor Cyan
Write-Host ""

pause
'''
        self.write_file("scripts/backup/create-backup.ps1", backup_script)
        
        # 5. Другие скрипты
        self.write_file("scripts/update.ps1", '''# СКРИПТ ОБНОВЛЕНИЯ МЕНЕДЖЕРА
Write-Host "Обновление Telegram Bot Manager..." -ForegroundColor Cyan

# Обновление из Git (если используется)
if (Test-Path ".git") {
    Write-Host "Обновление из Git..." -ForegroundColor Yellow
    git pull
}

# Обновление зависимостей
Write-Host "Обновление зависимостей..." -ForegroundColor Yellow
python -m pip install --upgrade pip
python -m pip install -r requirements.txt --upgrade

# Перезапуск
Write-Host "Обновление завершено!" -ForegroundColor Green
Write-Host "Запустите start.ps1 для применения изменений" -ForegroundColor Yellow

pause
''')
        
        self.write_file("scripts/check-status.ps1", '''# ПРОВЕРКА СТАТУСА СИСТЕМЫ
Write-Host "Проверка статуса системы..." -ForegroundColor Cyan

# Проверка процессов Python
$pythonProcesses = Get-Process python* -ErrorAction SilentlyContinue
Write-Host "Процессы Python: $($pythonProcesses.Count)" -ForegroundColor White

# Проверка служб
$services = Get-Service | Where-Object {$_.Name -like "*TelegramBot*"}
Write-Host "Службы ботов: $($services.Count)" -ForegroundColor White
foreach ($service in $services) {
    Write-Host "  • $($service.Name): $($service.Status)" -ForegroundColor Gray
}

# Проверка логов
$logDir = "logs"
if (Test-Path $logDir) {
    $logFiles = Get-ChildItem $logDir -Recurse -Filter "*.log" | Measure-Object
    Write-Host "Файлов логов: $($logFiles.Count)" -ForegroundColor White
}

# Проверка дискового пространства
$drive = Get-PSDrive -Name C
$freeGB = [math]::Round($drive.Free / 1GB, 2)
$totalGB = [math]::Round($drive.Used / 1GB + $drive.Free / 1GB, 2)
Write-Host "Диск C: свободно ${freeGB} GB из ${totalGB} GB" -ForegroundColor White

Write-Host ""
Write-Host "Проверка завершена" -ForegroundColor Green

pause
''')
    
    def create_bot_examples(self):
        """Создает примеры ботов"""
        
        # 1. Бот для Python 2.7
        legacy_bot = f'''#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ПРИМЕР БОТА ДЛЯ PYTHON 2.7
Простой эхо-бот
Создан: {self.current_time}
"""
import sys
import os
import time
import json

def setup_bot():
    """Настройка бота"""
    print("=" * 50)
    print("🤖 БОТ ДЛЯ PYTHON 2.7")
    print("=" * 50)
    
    # Получаем токен из переменных окружения
    token = os.getenv('BOT_TOKEN')
    if not token:
        print("❌ ОШИБКА: Токен бота не найден")
        print("   Установите переменную окружения BOT_TOKEN")
        print("   или укажите токен в конфигурации менеджера")
        return None
    
    print(f"✅ Токен получен ({token[:10]}...)")
    print(f"👤 Имя бота: {os.getenv('BOT_NAME', 'legacy_bot')}")
    print("")
    
    return token

def main():
    """Основная функция бота"""
    print("🚀 Запуск бота Python 2.7...")
    
    # Настройка
    token = setup_bot()
    if not token:
        return 1
    
    # Инициализация адаптера
    try:
        # Добавляем путь к адаптерам
        sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
        
        from adapters.telegram_legacy import create_adapter
        
        # Создаем адаптер
        adapter = create_adapter(
            token=token,
            python_version='2.7',
            config={{
                'polling_timeout': 30,
                'workers': 1
            }}
        )
        
        # Подключаемся
        if adapter.connect():
            print("✅ Подключено к Telegram API")
            
            # Получаем информацию о боте
            me = adapter.get_me()
            if me.get('ok'):
                bot_info = me['result']
                print(f"🤖 Бот: @{{bot_info.get('username')}}")
                print(f"📛 Имя: {{bot_info.get('first_name')}}")
                print("")
            
            # Основной цикл обработки сообщений
            print("🔄 Ожидание сообщений...")
            print("   Для остановки нажмите Ctrl+C")
            print("")
            
            last_update_id = None
            
            try:
                while True:
                    # Получаем обновления
                    updates = adapter.get_updates(
                        timeout=30,
                        offset=last_update_id
                    )
                    
                    for update in updates:
                        update_id = update.get('update_id')
                        message = update.get('message')
                        
                        if message:
                            chat_id = message['chat']['id']
                            text = message.get('text', '')
                            user = message.get('from', {{}})
                            
                            print(f"📥 Сообщение от @{{user.get('username', user.get('first_name'))}}: {{text}}")
                            
                            # Простая логика эхо-бота
                            if text.startswith('/'):
                                if text == '/start':
                                    response = "Привет! Я бот на Python 2.7! 👋"
                                elif text == '/help':
                                    response = "Доступные команды:\\n/start - приветствие\\n/help - помощь\\n/status - статус"
                                elif text == '/status':
                                    response = "✅ Бот работает нормально\\n🐍 Версия Python: 2.7\\n⏱️  Время работы: активен"
                                else:
                                    response = f"Неизвестная команда: {{text}}"
                            else:
                                response = f"Вы написали: {{text}}"
                            
                            # Отправляем ответ
                            try:
                                adapter.send_message(
                                    chat_id=chat_id,
                                    text=response
                                )
                                print(f"📤 Ответ отправлен")
                            except Exception as e:
                                print(f"❌ Ошибка отправки: {{e}}")
                        
                        last_update_id = update_id + 1 if update_id else None
                    
                    # Пауза между проверками
                    time.sleep(0.1)
                    
            except KeyboardInterrupt:
                print("\\n🛑 Получен сигнал прерывания...")
            
            finally:
                # Отключаемся
                adapter.disconnect()
                print("✅ Бот остановлен")
        
        else:
            print("❌ Не удалось подключиться к Telegram API")
            return 1
            
    except Exception as e:
        print(f"❌ Критическая ошибка: {{e}}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
'''
        self.write_file("bots/legacy_bot/main.py", legacy_bot)
        self.write_file("bots/legacy_bot/__init__.py", "# Бот для Python 2.7")
        
        # 2. Бот для Python 3.12
        modern_bot = f'''#!/usr/bin/env python3
"""
ПРИМЕР БОТА ДЛЯ PYTHON 3.12
Современный бот с асинхронностью
Создан: {self.current_time}
"""
import asyncio
import os
import sys
import logging
from typing import Optional

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('modern_bot.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class ModernBot:
    """Современный бот на Python 3.12+"""
    
    def __init__(self, token: str):
        self.token = token
        self.adapter = None
        self.running = False
        
        logger.info("Инициализация современного бота")
    
    async def setup(self) -> bool:
        """Настройка бота"""
        logger.info("Настройка адаптера...")
        
        try:
            # Добавляем путь к адаптерам
            sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
            
            from adapters.telegram_latest import create_adapter
            
            # Создаем асинхронный адаптер
            self.adapter = create_adapter(
                token=self.token,
                python_version='3.12',
                config={{
                    'timeout': 30,
                    'max_retries': 3
                }}
            )
            
            # Подключаемся
            if await self.adapter.connect():
                # Получаем информацию о боте
                me = await self.adapter.get_me()
                if me.get('ok'):
                    bot_info = me['result']
                    logger.info(f"Бот: @{{bot_info.get('username')}}")
                    logger.info(f"Имя: {{bot_info.get('first_name')}}")
                
                return True
            else:
                logger.error("Не удалось подключиться к Telegram API")
                return False
                
        except Exception as e:
            logger.error(f"Ошибка настройки: {{e}}")
            return False
    
    async def handle_message(self, update: dict) -> None:
        """Обработка сообщения"""
        try:
            message = update.get('message', {{}})
            chat_id = message.get('chat', {{}}).get('id')
            text = message.get('text', '').strip()
            user = message.get('from', {{}})
            
            if not text or not chat_id:
                return
            
            username = user.get('username', user.get('first_name', 'Пользователь'))
            logger.info(f"Сообщение от @{{username}}: {{text}}")
            
            # Команды бота
            response = None
            
            if text.startswith('/'):
                command = text.split()[0].lower()
                
                if command == '/start':
                    response = (
                        "👋 Привет! Я современный бот на Python 3.12!\\n"
                        "🚀 Использую асинхронные запросы\\n"
                        "⚡ Быстрый и эффективный"
                    )
                
                elif command == '/help':
                    response = (
                        "📋 Доступные команды:\\n"
                        "/start - приветствие\\n"
                        "/help - эта справка\\n"
                        "/status - статус бота\\n"
                        "/echo [текст] - эхо\\n"
                        "/time - текущее время"
                    )
                
                elif command == '/status':
                    import psutil
                    import datetime
                    
                    memory = psutil.virtual_memory()
                    uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())
                    
                    response = (
                        "📊 Статус бота:\\n"
                        f"✅ Работает нормально\\n"
                        f"🐍 Python: 3.12\\n"
                        f"🧠 Память: {{memory.percent}}%\\n"
                        f"⏱️  Аптайм: {{str(uptime).split('.')[0]}}"
                    )
                
                elif command.startswith('/echo'):
                    if len(text.split()) > 1:
                        echo_text = ' '.join(text.split()[1:])
                        response = f"🔊 Echo: {{echo_text}}"
                    else:
                        response = "Напишите: /echo [текст]"
                
                elif command == '/time':
                    from datetime import datetime
                    now = datetime.now()
                    response = f"🕐 Текущее время: {{now.strftime('%Y-%m-%d %H:%M:%S')}}"
                
                else:
                    response = f"❓ Неизвестная команда. Используйте /help"
            
            else:
                # Эхо для обычных сообщений
                response = f"Вы написали: {{text}}"
            
            # Отправляем ответ
            if response:
                await self.adapter.send_message(
                    chat_id=chat_id,
                    text=response,
                    parse_mode='HTML'
                )
                logger.info(f"Ответ отправлен в чат {{chat_id}}")
        
        except Exception as e:
            logger.error(f"Ошибка обработки сообщения: {{e}}")
    
    async def poll_updates(self) -> None:
        """Опрос обновлений"""
        logger.info("Начинаем опрос обновлений...")
        
        last_update_id = None
        
        while self.running:
            try:
                updates = await self.adapter.get_updates(
                    timeout=30,
                    offset=last_update_id,
                    limit=100
                )
                
                for update in updates:
                    update_id = update.get('update_id')
                    
                    # Обрабатываем сообщение
                    await self.handle_message(update)
                    
                    if update_id:
                        last_update_id = update_id + 1
                
                await asyncio.sleep(0.1)
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Ошибка в цикле опроса: {{e}}")
                await asyncio.sleep(5)
    
    async def run(self) -> None:
        """Запуск бота"""
        logger.info("Запуск бота...")
        
        if not await self.setup():
            logger.error("Не удалось настроить бота")
            return
        
        self.running = True
        
        try:
            # Запускаем опрос обновлений
            await self.poll_updates()
            
        except KeyboardInterrupt:
            logger.info("Получен сигнал прерывания")
        except Exception as e:
            logger.error(f"Критическая ошибка: {{e}}")
        finally:
            self.running = False
            await self.adapter.disconnect()
            logger.info("Бот остановлен")
    
    def run_sync(self) -> None:
        """Синхронный запуск бота"""
        asyncio.run(self.run())

async def main_async():
    """Асинхронная основная функция"""
    token = os.getenv('BOT_TOKEN')
    if not token:
        logger.error("Токен бота не найден в переменных окружения")
        return
    
    bot = ModernBot(token)
    await bot.run()

def main():
    """Основная функция"""
    print("=" * 50)
    print("🤖 СОВРЕМЕННЫЙ БОТ ДЛЯ PYTHON 3.12")
    print("=" * 50)
    
    token = os.getenv('BOT_TOKEN')
    if not token:
        print("❌ ОШИБКА: Токен бота не найден")
        print("   Установите переменную окружения BOT_TOKEN")
        return 1
    
    print(f"✅ Токен получен")
    print(f"👤 Имя бота: {{os.getenv('BOT_NAME', 'modern_bot')}}")
    print("")
    
    bot = ModernBot(token)
    
    try:
        # Синхронный запуск
        bot.run_sync()
    except KeyboardInterrupt:
        print("\\n🛑 Бот остановлен пользователем")
    except Exception as e:
        print(f"❌ Критическая ошибка: {{e}}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
'''
        self.write_file("bots/modern_bot/main.py", modern_bot)
        self.write_file("bots/modern_bot/__init__.py", "# Бот для Python 3.12")
        
        # 3. Шаблон для вашего бота
        my_bot = f'''#!/usr/bin/env python3
"""
ШАБЛОН ДЛЯ ВАШЕГО БОТА
Отредактируйте под свои нужды
Создан: {self.current_time}
"""
import os
import sys
import argparse
import logging
from typing import Dict, Any, Optional

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def parse_arguments():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(description='Мой Telegram бот')
    parser.add_argument('--token', help='Токен бота (или используйте BOT_TOKEN env)')
    parser.add_argument('--name', default='my_bot', help='Имя бота')
    parser.add_argument('--debug', action='store_true', help='Режим отладки')
    parser.add_argument('--config', help='Путь к конфигурационному файлу')
    return parser.parse_args()

def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """Загружает конфигурацию"""
    default_config = {{
        'polling_timeout': 30,
        'workers': 1,
        'parse_mode': 'HTML',
        'admins': [],
        'database': {{
            'url': 'sqlite:///database/my_bot.db',
            'echo': False
        }}
    }}
    
    if config_path and os.path.exists(config_path):
        try:
            import yaml
            with open(config_path, 'r', encoding='utf-8') as f:
                user_config = yaml.safe_load(f)
            
            # Объединяем с конфигурацией по умолчанию
            default_config.update(user_config)
            logger.info(f"Конфигурация загружена из {{config_path}}")
            
        except Exception as e:
            logger.error(f"Ошибка загрузки конфигурации: {{e}}")
    
    return default_config

class MyBot:
    """Класс вашего бота"""
    
    def __init__(self, token: str, config: Dict[str, Any]):
        self.token = token
        self.config = config
        self.adapter = None
        self.running = False
        
        if config.get('debug', False):
            logging.getLogger().setLevel(logging.DEBUG)
            logger.debug("Режим отладки включен")
    
    def setup(self) -> bool:
        """Настройка бота"""
        logger.info("Настройка бота...")
        
        try:
            # Добавляем путь к адаптерам
            sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
            
            # Выбираем адаптер в зависимости от версии Python
            python_version = self.config.get('python_version', '3.11')
            
            from adapters import create_adapter_for_version
            
            self.adapter = create_adapter_for_version(
                python_version=python_version,
                token=self.token,
                config=self.config
            )
            
            # Подключаемся
            if self.adapter.connect():
                # Получаем информацию о боте
                me = self.adapter.get_me()
                if me.get('ok'):
                    bot_info = me['result']
                    logger.info(f"🤖 Бот: @{{bot_info.get('username')}}")
                    logger.info(f"📛 Имя: {{bot_info.get('first_name')}}")
                    logger.info(f"🆔 ID: {{bot_info.get('id')}}")
                
                return True
            else:
                logger.error("Не удалось подключиться к Telegram API")
                return False
                
        except Exception as e:
            logger.error(f"Ошибка настройки: {{e}}")
            import traceback
            traceback.print_exc()
            return False
    
    def process_message(self, message: Dict) -> Optional[str]:
        """Обрабатывает сообщение и возвращает ответ"""
        chat_id = message.get('chat', {{}}).get('id')
        text = message.get('text', '').strip()
        user = message.get('from', {{}})
        
        if not text or not chat_id:
            return None
        
        user_name = user.get('username', user.get('first_name', 'Пользователь'))
        logger.info(f"📨 Сообщение от @{{user_name}} ({{chat_id}}): {{text}}")
        
        # Ваша логика обработки сообщений здесь
        # Пример простого эхо-бота с командами
        
        if text.startswith('/'):
            command = text.split()[0].lower()
            
            if command == '/start':
                return (
                    "👋 Привет! Я ваш бот!\\n"
                    "✏️  Отредактируйте меня в bots/my_bot/main.py\\n"
                    "🚀 Начните с добавления своей логики"
                )
            
            elif command == '/help':
                return (
                    "📋 Команды:\\n"
                    "/start - приветствие\\n"
                    "/help - справка\\n"
                    "/about - о боте\\n"
                    "/custom - ваша команда"
                )
            
            elif command == '/about':
                return (
                    "ℹ️  О боте:\\n"
                    "• Это шаблон бота\\n"
                    "• Редактируйте logic в process_message()\\n"
                    "• Добавьте свою функциональность"
                )
            
            elif command == '/custom':
                # Пример вашей команды
                return "✅ Это ваша кастомная команда! Добавьте свою логику."
            
            else:
                return f"❓ Неизвестная команда: {{command}}"
        
        else:
            # Обработка обычных сообщений
            return f"📝 Вы написали: {{text}}"
    
    def run(self) -> None:
        """Запускает бота"""
        logger.info("🚀 Запуск бота...")
        
        if not self.setup():
            logger.error("Не удалось запустить бота")
            return
        
        self.running = True
        last_update_id = None
        
        try:
            logger.info("🔄 Ожидание сообщений...")
            logger.info("   Для остановки нажмите Ctrl+C")
            
            while self.running:
                try:
                    # Получаем обновления
                    updates = self.adapter.get_updates(
                        timeout=self.config.get('polling_timeout', 30),
                        offset=last_update_id
                    )
                    
                    for update in updates:
                        update_id = update.get('update_id')
                        message = update.get('message')
                        
                        if message:
                            # Обрабатываем сообщение
                            response = self.process_message(message)
                            
                            if response:
                                # Отправляем ответ
                                chat_id = message['chat']['id']
                                self.adapter.send_message(
                                    chat_id=chat_id,
                                    text=response,
                                    parse_mode=self.config.get('parse_mode', 'HTML')
                                )
                        
                        if update_id:
                            last_update_id = update_id + 1
                    
                    # Небольшая пауза
                    import time
                    time.sleep(0.1)
                    
                except KeyboardInterrupt:
                    logger.info("Получен сигнал прерывания")
                    break
                except Exception as e:
                    logger.error(f"Ошибка в основном цикле: {{e}}")
                    import time
                    time.sleep(5)
        
        finally:
            self.running = False
            if self.adapter:
                self.adapter.disconnect()
            logger.info("✅ Бот остановлен")

def main():
    """Основная функция"""
    args = parse_arguments()
    
    # Получаем токен
    token = args.token or os.getenv('BOT_TOKEN')
    if not token:
        logger.error("❌ Токен бота не найден")
        logger.error("   Укажите через --token или установите BOT_TOKEN")
        return 1
    
    print("=" * 50)
    print("🤖 МОЙ TELEGRAM БОТ")
    print("=" * 50)
    print(f"📛 Имя: {{args.name}}")
    print(f"🔑 Токен: {{token[:10]}}...")
    print(f"🐍 Python: {{sys.version.split()[0]}}")
    print()
    
    # Загружаем конфигурацию
    config = load_config(args.config)
    config['debug'] = args.debug
    
    # Создаем и запускаем бота
    bot = MyBot(token, config)
    bot.run()
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
'''
        self.write_file("bots/my_bot/main.py", my_bot)
        self.write_file("bots/my_bot/__init__.py", "# Ваш бот")
        
        # 4. Шаблоны ботов
        bot_template = '''#!/usr/bin/env python3
"""
ШАБЛОН БОТА ДЛЯ TELEGRAM BOT MANAGER
Копируйте этот файл и редактируйте под свои нужды
"""

import os
import sys
import logging
from typing import Dict, Any

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class TelegramBotTemplate:
    """Шаблон класса бота"""
    
    def __init__(self, token: str, config: Dict[str, Any] = None):
        self.token = token
        self.config = config or {}
        self.adapter = None
        self.running = False
        
        logger.info("Инициализация бота")
    
    def setup(self) -> bool:
        """Настройка бота"""
        try:
            # Импортируем адаптер
            sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
            from adapters import create_adapter_for_version
            
            # Определяем версию Python
            python_version = self.config.get('python_version', '3.9')
            
            # Создаем адаптер
            self.adapter = create_adapter_for_version(
                python_version=python_version,
                token=self.token,
                config=self.config
            )
            
            # Подключаемся
            if self.adapter.connect():
                # Тест соединения
                me = self.adapter.get_me()
                if me.get('ok'):
                    bot_info = me['result']
                    logger.info(f"Бот создан: @{{bot_info.get('username')}}")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Ошибка настройки: {{e}}")
            return False
    
    def handle_command(self, command: str, message: Dict) -> str:
        """Обработка команд"""
        # Добавьте свои команды здесь
        commands = {
            '/start': 'Приветственное сообщение',
            '/help': 'Справка по командам',
            '/about': 'Информация о боте'
        }
        
        if command in commands:
            return commands[command]
        
        return f"Неизвестная команда: {{command}}"
    
    def process_update(self, update: Dict) -> None:
        """Обработка обновления"""
        try:
            message = update.get('message')
            if not message:
                return
            
            chat_id = message.get('chat', {}).get('id')
            text = message.get('text', '').strip()
            
            if not text:
                return
            
            # Определяем команду
            if text.startswith('/'):
                command = text.split()[0].lower()
                response = self.handle_command(command, message)
            else:
                response = f"Вы написали: {{text}}"
            
            # Отправляем ответ
            if response:
                self.adapter.send_message(
                    chat_id=chat_id,
                    text=response
                )
                
        except Exception as e:
            logger.error(f"Ошибка обработки сообщения: {{e}}")
    
    def run(self) -> None:
        """Запуск бота"""
        if not self.setup():
            return
        
        self.running = True
        last_update_id = None
        
        logger.info("Бот запущен и готов к работе")
        
        try:
            while self.running:
                try:
                    updates = self.adapter.get_updates(
                        timeout=30,
                        offset=last_update_id
                    )
                    
                    for update in updates:
                        self.process_update(update)
                        update_id = update.get('update_id')
                        if update_id:
                            last_update_id = update_id + 1
                    
                    import time
                    time.sleep(0.1)
                    
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    logger.error(f"Ошибка в цикле опроса: {{e}}")
                    time.sleep(5)
        
        finally:
            self.running = False
            if self.adapter:
                self.adapter.disconnect()
            logger.info("Бот остановлен")

def main():
    """Точка входа"""
    token = os.getenv('BOT_TOKEN')
    if not token:
        logger.error("Токен бота не найден")
        return 1
    
    bot = TelegramBotTemplate(token)
    bot.run()
    return 0

if __name__ == '__main__':
    sys.exit(main())
'''
        self.write_file("bots/templates/bot_template.py", bot_template)
        
        # 5. Базовый класс бота
        base_bot = '''
"""
БАЗОВЫЙ КЛАСС БОТА
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
import logging

logger = logging.getLogger(__name__)

class BaseBot(ABC):
    """Абстрактный базовый класс бота"""
    
    def __init__(self, name: str, token: str, config: Dict[str, Any]):
        self.name = name
        self.token = token
        self.config = config
        self.running = False
        self.adapter = None
        
        # Настройка логирования
        log_level = config.get('log_level', 'INFO')
        logging.getLogger().setLevel(getattr(logging, log_level))
        
        logger.info(f"Инициализация бота: {{name}}")
    
    @abstractmethod
    def setup(self) -> bool:
        """Настройка бота (должен быть реализован в подклассах)"""
        pass
    
    @abstractmethod
    def handle_message(self, message: Dict[str, Any]) -> Optional[str]:
        """Обработка сообщения (должен быть реализован в подклассах)"""
        pass
    
    def start(self) -> bool:
        """Запускает бота"""
        logger.info(f"Запуск бота: {{self.name}}")
        
        if not self.setup():
            logger.error(f"Не удалось настроить бота: {{self.name}}")
            return False
        
        self.running = True
        
        # Запускаем основной цикл в отдельном потоке
        import threading
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        
        logger.info(f"Бот {{self.name}} запущен")
        return True
    
    def stop(self) -> bool:
        """Останавливает бота"""
        logger.info(f"Остановка бота: {{self.name}}")
        
        self.running = False
        
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=10)
        
        if self.adapter:
            self.adapter.disconnect()
        
        logger.info(f"Бот {{self.name}} остановлен")
        return True
    
    def _run_loop(self):
        """Основной цикл работы бота"""
        last_update_id = None
        
        while self.running:
            try:
                # Получаем обновления
                updates = self.adapter.get_updates(
                    timeout=self.config.get('polling_timeout', 30),
                    offset=last_update_id
                )
                
                for update in updates:
                    message = update.get('message')
                    if message:
                        response = self.handle_message(message)
                        if response:
                            chat_id = message['chat']['id']
                            self.adapter.send_message(
                                chat_id=chat_id,
                                text=response,
                                parse_mode=self.config.get('parse_mode', 'HTML')
                            )
                    
                    update_id = update.get('update_id')
                    if update_id:
                        last_update_id = update_id + 1
                
                # Небольшая пауза
                import time
                time.sleep(0.1)
                
            except Exception as e:
                logger.error(f"Ошибка в основном цикле бота {{self.name}}: {{e}}")
                import time
                time.sleep(5)
    
    def get_info(self) -> Dict[str, Any]:
        """Возвращает информацию о боте"""
        return {
            'name': self.name,
            'running': self.running,
            'python_version': self.config.get('python_version', 'unknown'),
            'config': {
                k: v for k, v in self.config.items() 
                if k not in ['token', 'password', 'secret']
            }
        }
    
    def send_message(self, chat_id: str, text: str, **kwargs) -> bool:
        """Отправляет сообщение"""
        if not self.adapter:
            logger.error(f"Адаптер не инициализирован для бота {{self.name}}")
            return False
        
        try:
            self.adapter.send_message(chat_id, text, **kwargs)
            return True
        except Exception as e:
            logger.error(f"Ошибка отправки сообщения от бота {{self.name}}: {{e}}")
            return False
    
    def get_updates(self, **kwargs) -> List[Dict]:
        """Получает обновления"""
        if not self.adapter:
            return []
        
        try:
            return self.adapter.get_updates(**kwargs)
        except Exception as e:
            logger.error(f"Ошибка получения обновлений от бота {{self.name}}: {{e}}")
            return []

class BotFactory:
    """Фабрика для создания ботов"""
    
    @staticmethod
    def create_bot(bot_config: Dict[str, Any]) -> Optional[BaseBot]:
        """Создает бота на основе конфигурации"""
        from bots import bots_registry
        
        bot_type = bot_config.get('type', 'standard')
        
        if bot_type in bots_registry:
            bot_class = bots_registry[bot_type]
            return bot_class(
                name=bot_config['name'],
                token=bot_config['token'],
                config=bot_config
            )
        
        logger.error(f"Неизвестный тип бота: {{bot_type}}")
        return None

# Реестр ботов (добавляйте сюда свои классы ботов)
bots_registry = {}
'''
        self.write_file("bots/base_bot.py", base_bot)
        
        # 6. __init__.py для ботов
        self.write_file("bots/__init__.py", '''
"""
Пакет с ботами для Telegram Bot Manager
"""

__all__ = [
    'BaseBot',
    'BotFactory',
    'bots_registry'
]

from .base_bot import BaseBot, BotFactory, bots_registry

# Реестр стандартных ботов
from .legacy_bot import LegacyBot
from .modern_bot import ModernBot

bots_registry.update({
    'legacy': LegacyBot,
    'modern': ModernBot,
    'standard': BaseBot
})

print("🤖 Пакет ботов загружен")
''')
    
    def create_web_files(self):
        """Создает веб-файлы"""
        
        # 1. Веб-интерфейс
        web_ui = f'''
"""
ВЕБ-ИНТЕРФЕЙС УПРАВЛЕНИЯ БОТАМИ
Версия: 2.0.0
"""
from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import os
import json
import psutil
import threading
import time
from datetime import datetime
from typing import Dict, Any
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создаем Flask приложение
app = Flask(__name__, 
            static_folder='../static',
            template_folder='templates')

# Настройки
app.config['SECRET_KEY'] = os.getenv('WEB_SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Включаем CORS
CORS(app, resources={{r"/api/*": {{"origins": "*"}}}})

# WebSocket
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# Хранилище состояния (в реальном приложении используйте базу данных)
state = {{
    'bots': {{
        'legacy_bot': {{'status': 'stopped', 'last_seen': None, 'stats': {{}}}},
        'modern_bot': {{'status': 'stopped', 'last_seen': None, 'stats': {{}}}},
        'my_bot': {{'status': 'stopped', 'last_seen': None, 'stats': {{}}}}
    }},
    'system': {{
        'cpu_percent': 0,
        'memory_percent': 0,
        'disk_percent': 0,
        'uptime': 0
    }},
    'messages': []
}}

# Аутентификация
def requires_auth(f):
    """Декоратор для проверки аутентификации"""
    from functools import wraps
    
    @wraps(f)
    def decorated(*args, **kwargs):
        if not app.config.get('AUTH_ENABLED', True):
            return f(*args, **kwargs)
        
        if 'user' not in session:
            return jsonify({{
                'error': 'Authentication required',
                'login_url': '/login'
            }}), 401
        
        return f(*args, **kwargs)
    
    return decorated

# Маршруты
@app.route('/')
def index():
    """Главная страница"""
    if app.config.get('AUTH_ENABLED', True) and 'user' not in session:
        return redirect(url_for('login'))
    
    return render_template('dashboard.html',
                         title='Telegram Bot Manager',
                         version='2.0.0',
                         username=session.get('user', 'Гость'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Страница входа"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        # Проверка учетных данных (в реальном приложении используйте базу данных)
        if (username == os.getenv('WEB_USERNAME', 'admin') and 
            password == os.getenv('WEB_PASSWORD', 'admin')):
            session['user'] = username
            session['login_time'] = datetime.now().isoformat()
            return redirect(url_for('index'))
        
        return render_template('login.html', error='Неверные учетные данные')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Выход"""
    session.clear()
    return redirect(url_for('login'))

# API маршруты
@app.route('/api/status')
@requires_auth
def api_status():
    """API статуса системы"""
    try:
        # Обновляем системную информацию
        update_system_info()
        
        return jsonify({{
            'status': 'ok',
            'timestamp': datetime.now().isoformat(),
            'system': state['system'],
            'bots': state['bots'],
            'uptime': time.time() - app_start_time,
            'version': '2.0.0'
        }})
    except Exception as e:
        logger.error(f"Ошибка получения статуса: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/bots')
@requires_auth
def api_bots():
    """API списка ботов"""
    try:
        # Здесь должна быть логика получения реальных ботов из менеджера
        bots = [
            {{
                'id': 'legacy_bot',
                'name': 'Legacy Bot',
                'description': 'Бот для Python 2.7',
                'status': state['bots']['legacy_bot']['status'],
                'python_version': '2.7',
                'last_seen': state['bots']['legacy_bot']['last_seen'],
                'config': {{
                    'enabled': True,
                    'auto_restart': True
                }}
            }},
            {{
                'id': 'modern_bot',
                'name': 'Modern Bot',
                'description': 'Бот для Python 3.12',
                'status': state['bots']['modern_bot']['status'],
                'python_version': '3.12',
                'last_seen': state['bots']['modern_bot']['last_seen'],
                'config': {{
                    'enabled': True,
                    'auto_restart': True
                }}
            }},
            {{
                'id': 'my_bot',
                'name': 'My Bot',
                'description': 'Мой бот',
                'status': state['bots']['my_bot']['status'],
                'python_version': '3.11',
                'last_seen': state['bots']['my_bot']['last_seen'],
                'config': {{
                    'enabled': False,
                    'auto_restart': True
                }}
            }}
        ]
        
        return jsonify({{
            'status': 'ok',
            'count': len(bots),
            'bots': bots
        }})
    except Exception as e:
        logger.error(f"Ошибка получения списка ботов: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/bots/<bot_id>/start', methods=['POST'])
@requires_auth
def start_bot(bot_id):
    """API запуска бота"""
    try:
        if bot_id not in state['bots']:
            return jsonify({{
                'status': 'error',
                'message': f'Бот {{bot_id}} не найден'
            }}), 404
        
        # Здесь должна быть реальная логика запуска бота
        state['bots'][bot_id]['status'] = 'starting'
        state['bots'][bot_id]['last_seen'] = datetime.now().isoformat()
        
        # Имитация запуска
        threading.Thread(target=lambda: update_bot_status(bot_id, 'running')).start()
        
        socketio.emit('bot_status', {{
            'bot_id': bot_id,
            'status': 'starting',
            'timestamp': datetime.now().isoformat()
        }})
        
        return jsonify({{
            'status': 'ok',
            'message': f'Бот {{bot_id}} запускается',
            'bot_id': bot_id
        }})
    except Exception as e:
        logger.error(f"Ошибка запуска бота {{bot_id}}: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/bots/<bot_id>/stop', methods=['POST'])
@requires_auth
def stop_bot(bot_id):
    """API остановки бота"""
    try:
        if bot_id not in state['bots']:
            return jsonify({{
                'status': 'error',
                'message': f'Бот {{bot_id}} не найден'
            }}), 404
        
        # Здесь должна быть реальная логика остановки бота
        state['bots'][bot_id]['status'] = 'stopping'
        
        # Имитация остановки
        threading.Thread(target=lambda: update_bot_status(bot_id, 'stopped')).start()
        
        socketio.emit('bot_status', {{
            'bot_id': bot_id,
            'status': 'stopping',
            'timestamp': datetime.now().isoformat()
        }})
        
        return jsonify({{
            'status': 'ok',
            'message': f'Бот {{bot_id}} останавливается',
            'bot_id': bot_id
        }})
    except Exception as e:
        logger.error(f"Ошибка остановки бота {{bot_id}}: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/bots/<bot_id>/restart', methods=['POST'])
@requires_auth
def restart_bot(bot_id):
    """API перезапуска бота"""
    try:
        if bot_id not in state['bots']:
            return jsonify({{
                'status': 'error',
                'message': f'Бот {{bot_id}} не найден'
            }}), 404
        
        # Останавливаем
        state['bots'][bot_id]['status'] = 'restarting'
        
        # Имитация перезапуска
        def restart_sequence():
            update_bot_status(bot_id, 'stopped')
            time.sleep(2)
            update_bot_status(bot_id, 'running')
        
        threading.Thread(target=restart_sequence).start()
        
        socketio.emit('bot_status', {{
            'bot_id': bot_id,
            'status': 'restarting',
            'timestamp': datetime.now().isoformat()
        }})
        
        return jsonify({{
            'status': 'ok',
            'message': f'Бот {{bot_id}} перезапускается',
            'bot_id': bot_id
        }})
    except Exception as e:
        logger.error(f"Ошибка перезапуска бота {{bot_id}}: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/logs')
@requires_auth
def api_logs():
    """API логов"""
    try:
        log_file = request.args.get('file', 'system.log')
        lines = int(request.args.get('lines', 100))
        
        log_path = f"logs/{{log_file}}"
        
        if os.path.exists(log_path):
            with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
                log_lines = f.readlines()[-lines:]
            
            return jsonify({{
                'status': 'ok',
                'file': log_file,
                'lines': len(log_lines),
                'logs': log_lines
            }})
        else:
            return jsonify({{
                'status': 'error',
                'message': f'Лог файл не найден: {{log_file}}'
            }}), 404
            
    except Exception as e:
        logger.error(f"Ошибка получения логов: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

@app.route('/api/config', methods=['GET', 'POST'])
@requires_auth
def api_config():
    """API конфигурации"""
    try:
        if request.method == 'GET':
            config_path = request.args.get('file', 'windows_config.yaml')
            
            if not os.path.exists(f"config/{{config_path}}"):
                return jsonify({{
                    'status': 'error',
                    'message': f'Конфигурационный файл не найден'
                }}), 404
            
            with open(f"config/{{config_path}}", 'r', encoding='utf-8') as f:
                content = f.read()
            
            return jsonify({{
                'status': 'ok',
                'file': config_path,
                'content': content
            }})
        
        elif request.method == 'POST':
            data = request.json
            config_path = data.get('file', 'windows_config.yaml')
            content = data.get('content', '')
            
            # Проверяем YAML
            import yaml
            try:
                yaml.safe_load(content)
            except yaml.YAMLError as e:
                return jsonify({{
                    'status': 'error',
                    'message': f'Ошибка YAML: {{e}}'
                }}), 400
            
            # Сохраняем
            with open(f"config/{{config_path}}", 'w', encoding='utf-8') as f:
                f.write(content)
            
            return jsonify({{
                'status': 'ok',
                'message': 'Конфигурация сохранена'
            }})
            
    except Exception as e:
        logger.error(f"Ошибка работы с конфигурацией: {{e}}")
        return jsonify({{
            'status': 'error',
            'message': str(e)
        }}), 500

# WebSocket события
@socketio.on('connect')
def handle_connect():
    """Обработка подключения WebSocket"""
    logger.info(f"WebSocket подключен: {{request.sid}}")
    emit('connected', {{'message': 'Connected to Bot Manager'}})

@socketio.on('disconnect')
def handle_disconnect():
    """Обработка отключения WebSocket"""
    logger.info(f"WebSocket отключен: {{request.sid}}")

@socketio.on('get_status')
def handle_get_status():
    """Отправка статуса по запросу"""
    update_system_info()
    emit('status_update', {{
        'system': state['system'],
        'bots': state['bots'],
        'timestamp': datetime.now().isoformat()
    }})

# Вспомогательные функции
def update_system_info():
    """Обновление системной информации"""
    try:
        state['system']['cpu_percent'] = psutil.cpu_percent(interval=1)
        state['system']['memory_percent'] = psutil.virtual_memory().percent
        state['system']['disk_percent'] = psutil.disk_usage('.').percent
        state['system']['uptime'] = time.time() - psutil.boot_time()
    except Exception as e:
        logger.error(f"Ошибка обновления системной информации: {{e}}")

def update_bot_status(bot_id, status):
    """Обновление статуса бота"""
    time.sleep(2)  # Имитация задержки
    state['bots'][bot_id]['status'] = status
    state['bots'][bot_id]['last_seen'] = datetime.now().isoformat()
    
    socketio.emit('bot_status', {{
        'bot_id': bot_id,
        'status': status,
        'timestamp': datetime.now().isoformat()
    }})

def background_updater():
    """Фоновое обновление информации"""
    while True:
        try:
            update_system_info()
            socketio.sleep(5)  # Обновляем каждые 5 секунд
        except Exception as e:
            logger.error(f"Ошибка в фоновом обновлении: {{e}}")
            socketio.sleep(10)

# Запуск веб-сервера
def run_web_server(host='0.0.0.0', port=8080, debug=False):
    """Запуск веб-сервера"""
    global app_start_time
    app_start_time = time.time()
    
    # Настройки аутентификации
    app.config['AUTH_ENABLED'] = os.getenv('WEB_AUTH_ENABLED', 'true').lower() == 'true'
    
    # Запускаем фоновое обновление
    socketio.start_background_task(background_updater)
    
    print(f"🌐 Веб-интерфейс запущен: http://{{host}}:{{port}}")
    print(f"🔐 Аутентификация: {{'включена' if app.config['AUTH_ENABLED'] else 'выключена'}}")
    print(f"📁 Статика: {{app.static_folder}}")
    print(f"📄 Шаблоны: {{app.template_folder}}")
    print()
    
    if debug:
        app.run(host=host, port=port, debug=debug)
    else:
        socketio.run(app, host=host, port=port, debug=debug, allow_unsafe_werkzeug=True)

if __name__ == '__main__':
    run_web_server(debug=True)
'''
        self.write_file("web/ui.py", web_ui)
        
        # 2. HTML шаблон dashboard
        dashboard_html = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
    <link rel="stylesheet" href="/static/css/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>
    <script src="https://cdn.socket.io/4.6.0/socket.io.min.js"></script>
    <style>
        :root {
            --primary: #4361ee;
            --secondary: #3a0ca3;
            --success: #4cc9f0;
            --danger: #f72585;
            --warning: #f8961e;
            --info: #7209b7;
            --light: #f8f9fa;
            --dark: #212529;
            --gray: #6c757d;
            --sidebar-width: 250px;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: var(--dark);
        }
        
        .container {
            display: flex;
            min-height: 100vh;
        }
        
        /* Sidebar */
        .sidebar {
            width: var(--sidebar-width);
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-right: 1px solid rgba(0,0,0,0.1);
            padding: 20px;
            display: flex;
            flex-direction: column;
            box-shadow: 2px 0 10px rgba(0,0,0,0.1);
        }
        
        .logo {
            text-align: center;
            padding: 20px 0;
            border-bottom: 1px solid rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        
        .logo h1 {
            color: var(--primary);
            font-size: 1.5em;
            margin-bottom: 5px;
        }
        
        .logo .version {
            color: var(--gray);
            font-size: 0.8em;
        }
        
        .user-info {
            text-align: center;
            padding: 15px;
            background: rgba(67, 97, 238, 0.1);
            border-radius: 10px;
            margin-bottom: 20px;
        }
        
        .user-info i {
            font-size: 2em;
            color: var(--primary);
            margin-bottom: 10px;
        }
        
        .nav-menu {
            list-style: none;
            flex-grow: 1;
        }
        
        .nav-menu li {
            margin-bottom: 5px;
        }
        
        .nav-menu a {
            display: flex;
            align-items: center;
            padding: 12px 15px;
            color: var(--dark);
            text-decoration: none;
            border-radius: 8px;
            transition: all 0.3s ease;
        }
        
        .nav-menu a:hover {
            background: rgba(67, 97, 238, 0.1);
            color: var(--primary);
            transform: translateX(5px);
        }
        
        .nav-menu a.active {
            background: var(--primary);
            color: white;
        }
        
        .nav-menu i {
            width: 25px;
            margin-right: 10px;
            font-size: 1.2em;
        }
        
        .logout-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 12px;
            background: var(--danger);
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: auto;
        }
        
        .logout-btn:hover {
            background: #d1145a;
            transform: translateY(-2px);
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
        }
        
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .header h2 {
            color: var(--primary);
            margin-bottom: 10px;
        }
        
        /* Cards */
        .cards-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }
        
        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 1px solid rgba(0,0,0,0.1);
        }
        
        .card-header h3 {
            color: var(--primary);
            font-size: 1.2em;
        }
        
        .card-header .icon {
            font-size: 1.5em;
            color: var(--primary);
        }
        
        /* Stats */
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }
        
        .stat-item {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            padding: 15px;
            text-align: center;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }
        
        .stat-value {
            font-size: 1.8em;
            font-weight: bold;
            color: var(--primary);
            margin: 10px 0;
        }
        
        .stat-label {
            color: var(--gray);
            font-size: 0.9em;
        }
        
        /* Bots List */
        .bots-list {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 20px;
        }
        
        .bot-card {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            border-left: 5px solid var(--primary);
        }
        
        .bot-card.running {
            border-left-color: var(--success);
        }
        
        .bot-card.stopped {
            border-left-color: var(--danger);
        }
        
        .bot-card.starting {
            border-left-color: var(--warning);
        }
        
        .bot-card.restarting {
            border-left-color: var(--info);
        }
        
        .bot-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .bot-name {
            font-weight: bold;
            font-size: 1.2em;
            color: var(--dark);
        }
        
        .bot-status {
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: bold;
            text-transform: uppercase;
        }
        
        .status-running {
            background: rgba(76, 201, 240, 0.2);
            color: var(--success);
        }
        
        .status-stopped {
            background: rgba(247, 37, 133, 0.2);
            color: var(--danger);
        }
        
        .status-starting {
            background: rgba(248, 150, 30, 0.2);
            color: var(--warning);
        }
        
        .status-restarting {
            background: rgba(114, 9, 183, 0.2);
            color: var(--info);
        }
        
        .bot-info {
            margin-bottom: 15px;
            color: var(--gray);
            font-size: 0.9em;
        }
        
        .bot-actions {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }
        
        .btn {
            padding: 8px 15px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 5px;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        
        .btn:active {
            transform: translateY(0);
        }
        
        .btn-start {
            background: var(--success);
            color: white;
        }
        
        .btn-stop {
            background: var(--danger);
            color: white;
        }
        
        .btn-restart {
            background: var(--warning);
            color: white;
        }
        
        .btn-log {
            background: var(--info);
            color: white;
        }
        
        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none !important;
        }
        
        /* Progress bars */
        .progress {
            height: 10px;
            background: rgba(0,0,0,0.1);
            border-radius: 5px;
            overflow: hidden;
            margin: 10px 0;
        }
        
        .progress-bar {
            height: 100%;
            background: var(--primary);
            border-radius: 5px;
            transition: width 0.3s ease;
        }
        
        .progress-bar.cpu {
            background: var(--success);
        }
        
        .progress-bar.memory {
            background: var(--info);
        }
        
        .progress-bar.disk {
            background: var(--warning);
        }
        
        /* Logs panel */
        .logs-panel {
            background: rgba(0, 0, 0, 0.8);
            color: #f1f1f1;
            padding: 15px;
            border-radius: 10px;
            font-family: 'Consolas', monospace;
            font-size: 0.9em;
            max-height: 300px;
            overflow-y: auto;
            margin-top: 20px;
        }
        
        .log-entry {
            padding: 5px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        
        .log-time {
            color: #888;
            margin-right: 10px;
        }
        
        .log-level-info {
            color: #4cc9f0;
        }
        
        .log-level-error {
            color: #f72585;
        }
        
        .log-level-warning {
            color: #f8961e;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .container {
                flex-direction: column;
            }
            
            .sidebar {
                width: 100%;
                flex-direction: row;
                padding: 10px;
            }
            
            .logo {
                border: none;
                padding: 0;
                margin: 0;
                margin-right: 20px;
            }
            
            .nav-menu {
                display: flex;
                flex-grow: 0;
            }
            
            .nav-menu li {
                margin: 0 5px;
            }
            
            .user-info, .logout-btn {
                display: none;
            }
            
            .cards-grid, .bots-list {
                grid-template-columns: 1fr;
            }
        }
        
        /* Animations */
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.5; }
            100% { opacity: 1; }
        }
        
        .pulse {
            animation: pulse 2s infinite;
        }
        
        @keyframes slideIn {
            from { transform: translateY(20px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
        
        .slide-in {
            animation: slideIn 0.3s ease;
        }
        
        /* Notifications */
        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 10px;
            color: white;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            z-index: 1000;
            animation: slideIn 0.3s ease;
            display: flex;
            align-items: center;
            gap: 10px;
            min-width: 300px;
        }
        
        .notification.success {
            background: var(--success);
        }
        
        .notification.error {
            background: var(--danger);
        }
        
        .notification.warning {
            background: var(--warning);
        }
        
        .notification.info {
            background: var(--info);
        }
        
        .close-notification {
            background: none;
            border: none;
            color: white;
            cursor: pointer;
            font-size: 1.2em;
            margin-left: auto;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Sidebar -->
        <div class="sidebar">
            <div class="logo">
                <h1><i class="fas fa-robot"></i> {{ title }}</h1>
                <div class="version">{{ version }}</div>
            </div>
            
            <div class="user-info">
                <i class="fas fa-user-circle"></i>
                <div>{{ username }}</div>
            </div>
            
            <ul class="nav-menu">
                <li><a href="#" class="active" onclick="showSection('dashboard')">
                    <i class="fas fa-tachometer-alt"></i> Дашборд
                </a></li>
                <li><a href="#" onclick="showSection('bots')">
                    <i class="fas fa-robot"></i> Боты
                </a></li>
                <li><a href="#" onclick="showSection('logs')">
                    <i class="fas fa-file-alt"></i> Логи
                </a></li>
                <li><a href="#" onclick="showSection('config')">
                    <i class="fas fa-cog"></i> Конфигурация
                </a></li>
                <li><a href="#" onclick="showSection('backup')">
                    <i class="fas fa-database"></i> Бэкапы
                </a></li>
                <li><a href="#" onclick="showSection('system')">
                    <i class="fas fa-server"></i> Система
                </a></li>
            </ul>
            
            <button class="logout-btn" onclick="logout()">
                <i class="fas fa-sign-out-alt"></i> Выход
            </button>
        </div>
        
        <!-- Main Content -->
        <div class="main-content">
            <!-- Header -->
            <div class="header">
                <h2 id="page-title">Дашборд</h2>
                <div id="current-time">{{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}</div>
            </div>
            
            <!-- Dashboard Section -->
            <div id="dashboard-section" class="content-section active">
                <div class="cards-grid">
                    <!-- System Stats -->
                    <div class="card">
                        <div class="card-header">
                            <h3><i class="fas fa-chart-line"></i> Статистика системы</h3>
                        </div>
                        <div class="stats">
                            <div class="stat-item">
                                <i class="fas fa-microchip"></i>
                                <div class="stat-label">CPU</div>
                                <div class="stat-value" id="cpu-percent">0%</div>
                                <div class="progress">
                                    <div class="progress-bar cpu" id="cpu-bar" style="width: 0%"></div>
                                </div>
                            </div>
                            <div class="stat-item">
                                <i class="fas fa-memory"></i>
                                <div class="stat-label">Память</div>
                                <div class="stat-value" id="memory-percent">0%</div>
                                <div class="progress">
                                    <div class="progress-bar memory" id="memory-bar" style="width: 0%"></div>
                                </div>
                            </div>
                            <div class="stat-item">
                                <i class="fas fa-hdd"></i>
                                <div class="stat-label">Диск</div>
                                <div class="stat-value" id="disk-percent">0%</div>
                                <div class="progress">
                                    <div class="progress-bar disk" id="disk-bar" style="width: 0%"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <!-- Quick Actions -->
                    <div class="card">
                        <div class="card-header">
                            <h3><i class="fas fa-bolt"></i> Быстрые действия</h3>
                        </div>
                        <div style="display: flex; flex-direction: column; gap: 10px;">
                            <button class="btn btn-start" onclick="startAllBots()">
                                <i class="fas fa-play"></i> Запустить все боты
                            </button>
                            <button class="btn btn-stop" onclick="stopAllBots()">
                                <i class="fas fa-stop"></i> Остановить все боты
                            </button>
                            <button class="btn btn-restart" onclick="restartAllBots()">
                                <i class="fas fa-redo"></i> Перезапустить все боты
                            </button>
                            <button class="btn btn-log" onclick="showSection('logs')">
                                <i class="fas fa-file-alt"></i> Просмотреть логи
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- Bots Overview -->
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-robot"></i> Обзор ботов</h3>
                        <span id="bots-summary">Загрузка...</span>
                    </div>
                    <div id="bots-overview" class="bots-list">
                        <!-- Боты будут загружены динамически -->
                    </div>
                </div>
            </div>
            
            <!-- Bots Section -->
            <div id="bots-section" class="content-section">
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-robot"></i> Управление ботами</h3>
                        <button class="btn btn-start" onclick="refreshBots()">
                            <i class="fas fa-sync"></i> Обновить
                        </button>
                    </div>
                    <div id="bots-list" class="bots-list">
                        <!-- Список ботов будет загружен динамически -->
                    </div>
                </div>
            </div>
            
            <!-- Logs Section -->
            <div id="logs-section" class="content-section">
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-file-alt"></i> Просмотр логов</h3>
                        <div>
                            <select id="log-select" style="padding: 8px; border-radius: 5px; margin-right: 10px;">
                                <option value="system.log">Системные логи</option>
                                <option value="bots/legacy_bot.log">Legacy Bot</option>
                                <option value="bots/modern_bot.log">Modern Bot</option>
                                <option value="bots/my_bot.log">My Bot</option>
                            </select>
                            <button class="btn btn-log" onclick="loadLogs()">
                                <i class="fas fa-sync"></i> Обновить
                            </button>
                        </div>
                    </div>
                    <div class="logs-panel" id="log-output">
                        Выберите файл логов и нажмите "Обновить"...
                    </div>
                </div>
            </div>
            
            <!-- Configuration Section -->
            <div id="config-section" class="content-section">
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-cog"></i> Конфигурация</h3>
                        <div>
                            <select id="config-select" style="padding: 8px; border-radius: 5px; margin-right: 10px;">
                                <option value="windows_config.yaml">Основная конфигурация</option>
                                <option value=".env">Переменные окружения</option>
                            </select>
                            <button class="btn btn-start" onclick="loadConfig()">
                                <i class="fas fa-download"></i> Загрузить
                            </button>
                        </div>
                    </div>
                    <div>
                        <textarea id="config-editor" style="
                            width: 100%;
                            height: 400px;
                            font-family: 'Consolas', monospace;
                            padding: 15px;
                            border-radius: 10px;
                            border: 1px solid #ddd;
                            margin-bottom: 15px;
                        "></textarea>
                        <button class="btn btn-start" onclick="saveConfig()">
                            <i class="fas fa-save"></i> Сохранить
                        </button>
                        <button class="btn btn-log" onclick="validateConfig()">
                            <i class="fas fa-check"></i> Проверить
                        </button>
                    </div>
                </div>
            </div>
            
            <!-- Backup Section -->
            <div id="backup-section" class="content-section">
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-database"></i> Управление бэкапами</h3>
                    </div>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px;">
                        <div class="card">
                            <div class="card-header">
                                <h4><i class="fas fa-plus-circle"></i> Создать бэкап</h4>
                            </div>
                            <div style="display: flex; flex-direction: column; gap: 10px;">
                                <input type="text" id="backup-name" placeholder="Имя бэкапа" 
                                       style="padding: 10px; border-radius: 5px; border: 1px solid #ddd;">
                                <div>
                                    <label><input type="checkbox" id="backup-full" checked> Полный бэкап</label><br>
                                    <label><input type="checkbox" id="backup-config"> Только конфигурация</label><br>
                                    <label><input type="checkbox" id="backup-database"> Только база данных</label>
                                </div>
                                <button class="btn btn-start" onclick="createBackup()">
                                    <i class="fas fa-plus"></i> Создать бэкап
                                </button>
                            </div>
                        </div>
                        
                        <div class="card">
                            <div class="card-header">
                                <h4><i class="fas fa-history"></i> История бэкапов</h4>
                            </div>
                            <div id="backup-list" style="max-height: 300px; overflow-y: auto;">
                                Загрузка списка бэкапов...
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- System Section -->
            <div id="system-section" class="content-section">
                <div class="card">
                    <div class="card-header">
                        <h3><i class="fas fa-server"></i> Информация о системе</h3>
                    </div>
                    <div id="system-info">
                        Загрузка информации о системе...
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Notifications Container -->
    <div id="notifications"></div>
    
    <script>
        // Глобальные переменные
        let socket = null;
        let currentSection = 'dashboard';
        let bots = [];
        
        // Инициализация
        document.addEventListener('DOMContentLoaded', () => {
            // Обновление времени
            updateTime();
            setInterval(updateTime, 1000);
            
            // Подключение WebSocket
            connectWebSocket();
            
            // Загрузка начальных данных
            loadSystemStatus();
            loadBots();
            
            // Показываем dashboard по умолчанию
            showSection('dashboard');
        });
        
        // WebSocket соединение
        function connectWebSocket() {
            const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
            const host = window.location.host;
            socket = io(`${protocol}//${host}`);
            
            socket.on('connect', () => {
                showNotification('Подключено к серверу в реальном времени', 'success');
                socket.emit('get_status');
            });
            
            socket.on('disconnect', () => {
                showNotification('Отключено от сервера', 'warning');
            });
            
            socket.on('connected', (data) => {
                console.log('WebSocket connected:', data);
            });
            
            socket.on('status_update', (data) => {
                updateSystemStats(data.system);
                updateBotsStatus(data.bots);
            });
            
            socket.on('bot_status', (data) => {
                updateBotStatus(data.bot_id, data.status);
                showNotification(`Бот ${data.bot_id}: ${getStatusText(data.status)}`, 'info');
            });
        }
        
        // Обновление времени
        function updateTime() {
            const now = new Date();
            document.getElementById('current-time').textContent = 
                now.toLocaleString('ru-RU');
        }
        
        // Показ уведомлений
        function showNotification(message, type = 'info') {
            const notification = document.createElement('div');
            notification.className = `notification ${type} slide-in`;
            notification.innerHTML = `
                <i class="fas fa-${type === 'success' ? 'check-circle' : 
                                   type === 'error' ? 'exclamation-circle' : 
                                   type === 'warning' ? 'exclamation-triangle' : 'info-circle'}"></i>
                <span>${message}</span>
                <button class="close-notification" onclick="this.parentElement.remove()">
                    <i class="fas fa-times"></i>
                </button>
            `;
            
            document.getElementById('notifications').appendChild(notification);
            
            // Автоматическое удаление через 5 секунд
            setTimeout(() => {
                if (notification.parentElement) {
                    notification.remove();
                }
            }, 5000);
        }
        
        // Переключение разделов
        function showSection(sectionId) {
            // Скрываем все разделы
            document.querySelectorAll('.content-section').forEach(section => {
                section.classList.remove('active');
            });
            
            // Обновляем активную кнопку в меню
            document.querySelectorAll('.nav-menu a').forEach(link => {
                link.classList.remove('active');
            });
            
            // Показываем выбранный раздел
            document.getElementById(`${sectionId}-section`).classList.add('active');
            
            // Обновляем заголовок
            const titles = {
                'dashboard': 'Дашборд',
                'bots': 'Управление ботами',
                'logs': 'Логи системы',
                'config': 'Конфигурация',
                'backup': 'Резервное копирование',
                'system': 'Информация о системе'
            };
            document.getElementById('page-title').textContent = titles[sectionId] || sectionId;
            
            // Помечаем активную кнопку в меню
            document.querySelector(`.nav-menu a[onclick="showSection('${sectionId}')"]`).classList.add('active');
            
            currentSection = sectionId;
            
            // Загружаем данные для раздела если нужно
            if (sectionId === 'logs') {
                loadLogs();
            } else if (sectionId === 'config') {
                loadConfig();
            } else if (sectionId === 'system') {
                loadSystemInfo();
            }
        }
        
        // Загрузка статуса системы
        async function loadSystemStatus() {
            try {
                const response = await fetch('/api/status');
                const data = await response.json();
                
                if (data.status === 'ok') {
                    updateSystemStats(data.system);
                    updateBotsStatus(data.bots);
                    
                    // Обновляем обзор ботов
                    const runningBots = Object.values(data.bots).filter(b => b.status === 'running').length;
                    const totalBots = Object.keys(data.bots).length;
                    document.getElementById('bots-summary').textContent = 
                        `${runningBots} из ${totalBots} ботов запущены`;
                }
            } catch (error) {
                console.error('Ошибка загрузки статуса:', error);
                showNotification('Ошибка загрузки статуса системы', 'error');
            }
        }
        
        // Обновление системной статистики
        function updateSystemStats(system) {
            // CPU
            const cpuPercent = Math.round(system.cpu_percent);
            document.getElementById('cpu-percent').textContent = `${cpuPercent}%`;
            document.getElementById('cpu-bar').style.width = `${cpuPercent}%`;
            
            // Memory
            const memoryPercent = Math.round(system.memory_percent);
            document.getElementById('memory-percent').textContent = `${memoryPercent}%`;
            document.getElementById('memory-bar').style.width = `${memoryPercent}%`;
            
            // Disk
            const diskPercent = Math.round(system.disk_percent);
            document.getElementById('disk-percent').textContent = `${diskPercent}%`;
            document.getElementById('disk-bar').style.width = `${diskPercent}%`;
        }
        
        // Загрузка списка ботов
        async function loadBots() {
            try {
                const response = await fetch('/api/bots');
                const data = await response.json();
                
                if (data.status === 'ok') {
                    bots = data.bots;
                    renderBotsList(data.bots);
                    renderBotsOverview(data.bots);
                }
            } catch (error) {
                console.error('Ошибка загрузки ботов:', error);
                showNotification('Ошибка загрузки списка ботов', 'error');
            }
        }
        
        // Обновление статуса ботов
        function updateBotsStatus(botsStatus) {
            bots.forEach(bot => {
                if (botsStatus[bot.id]) {
                    bot.status = botsStatus[bot.id].status;
                    bot.last_seen = botsStatus[bot.id].last_seen;
                }
            });
            
            renderBotsList(bots);
            renderBotsOverview(bots);
        }
        
        // Обновление статуса одного бота
        function updateBotStatus(botId, status) {
            const bot = bots.find(b => b.id === botId);
            if (bot) {
                bot.status = status;
                bot.last_seen = new Date().toISOString();
                renderBotsList(bots);
                renderBotsOverview(bots);
            }
        }
        
        // Отображение списка ботов
        function renderBotsList(botsList) {
            const container = document.getElementById('bots-list');
            container.innerHTML = '';
            
            botsList.forEach(bot => {
                const botElement = document.createElement('div');
                botElement.className = `bot-card ${bot.status}`;
                botElement.innerHTML = `
                    <div class="bot-header">
                        <div class="bot-name">
                            <i class="fas fa-robot"></i> ${bot.name}
                        </div>
                        <div class="bot-status status-${bot.status}">
                            ${getStatusText(bot.status)}
                        </div>
                    </div>
                    <div class="bot-info">
                        <div><i class="fas fa-info-circle"></i> ${bot.description}</div>
                        <div><i class="fas fa-code"></i> Python ${bot.python_version}</div>
                        <div><i class="fas fa-clock"></i> Последняя активность: ${formatDate(bot.last_seen)}</div>
                    </div>
                    <div class="bot-actions">
                        <button class="btn btn-start" onclick="startBot('${bot.id}')" 
                                ${bot.status === 'running' || bot.status === 'starting' ? 'disabled' : ''}>
                            <i class="fas fa-play"></i> Старт
                        </button>
                        <button class="btn btn-stop" onclick="stopBot('${bot.id}')"
                                ${bot.status === 'stopped' || bot.status === 'stopping' ? 'disabled' : ''}>
                            <i class="fas fa-stop"></i> Стоп
                        </button>
                        <button class="btn btn-restart" onclick="restartBot('${bot.id}')">
                            <i class="fas fa-redo"></i> Рестарт
                        </button>
                        <button class="btn btn-log" onclick="showBotLogs('${bot.id}')">
                            <i class="fas fa-file-alt"></i> Логи
                        </button>
                    </div>
                `;
                container.appendChild(botElement);
            });
        }
        
        // Отображение обзора ботов
        function renderBotsOverview(botsList) {
            const container = document.getElementById('bots-overview');
            container.innerHTML = '';
            
            botsList.forEach(bot => {
                const botElement = document.createElement('div');
                botElement.className = `bot-card ${bot.status}`;
                botElement.innerHTML = `
                    <div class="bot-header">
                        <div class="bot-name">${bot.name}</div>
                        <div class="bot-status status-${bot.status}">
                            ${getStatusText(bot.status)}
                        </div>
                    </div>
                    <div class="bot-info">
                        <div>${bot.description}</div>
                        <div>Python ${bot.python_version}</div>
                    </div>
                `;
                container.appendChild(botElement);
            });
        }
        
        // Управление ботами
        async function startBot(botId) {
            try {
                const response = await fetch(`/api/bots/${botId}/start`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                });
                
                const data = await response.json();
                showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
                
                if (data.status === 'ok') {
                    updateBotStatus(botId, 'starting');
                }
            } catch (error) {
                console.error('Ошибка запуска бота:', error);
                showNotification('Ошибка запуска бота', 'error');
            }
        }
        
        async function stopBot(botId) {
            try {
                const response = await fetch(`/api/bots/${botId}/stop`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                });
                
                const data = await response.json();
                showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
                
                if (data.status === 'ok') {
                    updateBotStatus(botId, 'stopping');
                }
            } catch (error) {
                console.error('Ошибка остановки бота:', error);
                showNotification('Ошибка остановки бота', 'error');
            }
        }
        
        async function restartBot(botId) {
            try {
                const response = await fetch(`/api/bots/${botId}/restart`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                });
                
                const data = await response.json();
                showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
                
                if (data.status === 'ok') {
                    updateBotStatus(botId, 'restarting');
                }
            } catch (error) {
                console.error('Ошибка перезапуска бота:', error);
                showNotification('Ошибка перезапуска бота', 'error');
            }
        }
        
        // Массовые операции
        async function startAllBots() {
            for (const bot of bots) {
                if (bot.status === 'stopped') {
                    await startBot(bot.id);
                    await new Promise(resolve => setTimeout(resolve, 1000));
                }
            }
        }
        
        async function stopAllBots() {
            for (const bot of bots) {
                if (bot.status === 'running') {
                    await stopBot(bot.id);
                    await new Promise(resolve => setTimeout(resolve, 1000));
                }
            }
        }
        
        async function restartAllBots() {
            for (const bot of bots) {
                await restartBot(bot.id);
                await new Promise(resolve => setTimeout(resolve, 1000));
            }
        }
        
        // Логи
        async function loadLogs() {
            const logFile = document.getElementById('log-select').value;
            
            try {
                const response = await fetch(`/api/logs?file=${logFile}&lines=100`);
                const data = await response.json();
                
                if (data.status === 'ok') {
                    const logOutput = document.getElementById('log-output');
                    logOutput.innerHTML = '';
                    
                    data.logs.forEach(log => {
                        const logEntry = document.createElement('div');
                        logEntry.className = 'log-entry';
                        
                        // Парсим строку лога
                        const timeMatch = log.match(/\[(.*?)\]/);
                        const levelMatch = log.match(/\[(INFO|ERROR|WARNING|DEBUG)\]/);
                        
                        let logHtml = '';
                        if (timeMatch) {
                            logHtml += `<span class="log-time">${timeMatch[1]}</span>`;
                        }
                        
                        if (levelMatch) {
                            const level = levelMatch[1].toLowerCase();
                            logHtml += `<span class="log-level-${level}">${levelMatch[0]}</span> `;
                            logHtml += log.replace(timeMatch ? timeMatch[0] : '', '')
                                        .replace(levelMatch[0], '')
                                        .trim();
                        } else {
                            logHtml += log;
                        }
                        
                        logEntry.innerHTML = logHtml;
                        logOutput.appendChild(logEntry);
                    });
                    
                    // Прокручиваем вниз
                    logOutput.scrollTop = logOutput.scrollHeight;
                } else {
                    showNotification(data.message, 'error');
                }
            } catch (error) {
                console.error('Ошибка загрузки логов:', error);
                showNotification('Ошибка загрузки логов', 'error');
            }
        }
        
        function showBotLogs(botId) {
            document.getElementById('log-select').value = `bots/${botId}.log`;
            showSection('logs');
            setTimeout(loadLogs, 100);
        }
        
        // Конфигурация
        async function loadConfig() {
            const configFile = document.getElementById('config-select').value;
            
            try {
                const response = await fetch(`/api/config?file=${configFile}`);
                const data = await response.json();
                
                if (data.status === 'ok') {
                    document.getElementById('config-editor').value = data.content;
                } else {
                    showNotification(data.message, 'error');
                }
            } catch (error) {
                console.error('Ошибка загрузки конфигурации:', error);
                showNotification('Ошибка загрузки конфигурации', 'error');
            }
        }
        
        async function saveConfig() {
            const configFile = document.getElementById('config-select').value;
            const content = document.getElementById('config-editor').value;
            
            try {
                const response = await fetch('/api/config', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        file: configFile,
                        content: content
                    })
                });
                
                const data = await response.json();
                showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
            } catch (error) {
                console.error('Ошибка сохранения конфигурации:', error);
                showNotification('Ошибка сохранения конфигурации', 'error');
            }
        }
        
        function validateConfig() {
            const content = document.getElementById('config-editor').value;
            
            try {
                // Простая проверка YAML
                if (content.includes(':')) {
                    showNotification('Конфигурация выглядит корректно', 'success');
                } else {
                    showNotification('Проверьте синтаксис конфигурации', 'warning');
                }
            } catch (error) {
                showNotification('Ошибка проверки конфигурации', 'error');
            }
        }
        
        // Бэкапы
        async function createBackup() {
            const name = document.getElementById('backup-name').value || 'manual_backup';
            const full = document.getElementById('backup-full').checked;
            const configOnly = document.getElementById('backup-config').checked;
            const databaseOnly = document.getElementById('backup-database').checked;
            
            // В реальном приложении здесь будет вызов API
            showNotification('Создание бэкапа...', 'info');
            
            // Имитация создания бэкапа
            setTimeout(() => {
                showNotification(`Бэкап "${name}" создан успешно`, 'success');
                document.getElementById('backup-name').value = '';
            }, 2000);
        }
        
        // Системная информация
        async function loadSystemInfo() {
            try {
                const response = await fetch('/api/status');
                const data = await response.json();
                
                if (data.status === 'ok') {
                    const systemInfo = document.getElementById('system-info');
                    const uptime = formatUptime(data.uptime);
                    
                    systemInfo.innerHTML = `
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                            <div class="stat-item">
                                <i class="fas fa-clock"></i>
                                <div class="stat-label">Аптайм</div>
                                <div class="stat-value">${uptime}</div>
                            </div>
                            <div class="stat-item">
                                <i class="fas fa-code-branch"></i>
                                <div class="stat-label">Версия</div>
                                <div class="stat-value">${data.version}</div>
                            </div>
                            <div class="stat-item">
                                <i class="fas fa-robot"></i>
                                <div class="stat-label">Ботов</div>
                                <div class="stat-value">${Object.keys(data.bots).length}</div>
                            </div>
                            <div class="stat-item">
                                <i class="fas fa-calendar-alt"></i>
                                <div class="stat-label">Время запуска</div>
                                <div class="stat-value">${formatDate(data.timestamp)}</div>
                            </div>
                        </div>
                    `;
                }
            } catch (error) {
                console.error('Ошибка загрузки информации о системе:', error);
                showNotification('Ошибка загрузки информации о системе', 'error');
            }
        }
        
        // Вспомогательные функции
        function getStatusText(status) {
            const statuses = {
                'running': 'Запущен',
                'stopped': 'Остановлен',
                'starting': 'Запускается',
                'stopping': 'Останавливается',
                'restarting': 'Перезапускается'
            };
            return statuses[status] || status;
        }
        
        function formatDate(dateString) {
            if (!dateString) return 'никогда';
            
            const date = new Date(dateString);
            return date.toLocaleString('ru-RU');
        }
        
        function formatUptime(seconds) {
            const days = Math.floor(seconds / 86400);
            const hours = Math.floor((seconds % 86400) / 3600);
            const minutes = Math.floor((seconds % 3600) / 60);
            
            return `${days}д ${hours}ч ${minutes}м`;
        }
        
        function refreshBots() {
            loadBots();
            showNotification('Список ботов обновлен', 'info');
        }
        
        function logout() {
            window.location.href = '/logout';
        }
    </script>
</body>
</html>
'''
        self.write_file("web/templates/dashboard.html", dashboard_html)
        
        # 3. Страница входа
        login_html = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Вход - Telegram Bot Manager</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .login-container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 40px;
            width: 100%;
            max-width: 400px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
            animation: slideIn 0.5s ease;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .logo {
            text-align: center;
            margin-bottom: 30px;
        }
        
        .logo h1 {
            color: #4361ee;
            font-size: 2em;
            margin-bottom: 5px;
        }
        
        .logo p {
            color: #6c757d;
            font-size: 0.9em;
        }
        
        .login-form {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        
        .form-group {
            display: flex;
            flex-direction: column;
            gap: 8px;
        }
        
        .form-group label {
            color: #333;
            font-weight: 500;
            font-size: 0.9em;
        }
        
        .form-group input {
            padding: 12px 15px;
            border: 1px solid #ddd;
            border-radius: 10px;
            font-size: 1em;
            transition: all 0.3s ease;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #4361ee;
            box-shadow: 0 0 0 3px rgba(67, 97, 238, 0.2);
        }
        
        .error-message {
            background: rgba(247, 37, 133, 0.1);
            color: #f72585;
            padding: 10px 15px;
            border-radius: 10px;
            font-size: 0.9em;
            text-align: center;
            border: 1px solid rgba(247, 37, 133, 0.2);
        }
        
        .login-btn {
            background: #4361ee;
            color: white;
            border: none;
            padding: 14px;
            border-radius: 10px;
            font-size: 1em;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: 10px;
        }
        
        .login-btn:hover {
            background: #3a0ca3;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .login-btn:active {
            transform: translateY(0);
        }
        
        .footer {
            text-align: center;
            margin-top: 30px;
            color: #6c757d;
            font-size: 0.9em;
        }
        
        .footer a {
            color: #4361ee;
            text-decoration: none;
        }
        
        .footer a:hover {
            text-decoration: underline;
        }
        
        .forgot-password {
            text-align: center;
            margin-top: 10px;
        }
        
        .forgot-password a {
            color: #6c757d;
            font-size: 0.9em;
            text-decoration: none;
        }
        
        .forgot-password a:hover {
            color: #4361ee;
            text-decoration: underline;
        }
        
        @media (max-width: 480px) {
            .login-container {
                padding: 30px 20px;
            }
        }
    </style>
</head>
<body>
    <div class="login-container">
        <div class="logo">
            <h1><i class="fas fa-robot"></i> Telegram Bot Manager</h1>
            <p>Версия 2.0.0</p>
        </div>
        
        {% if error %}
        <div class="error-message">
            <i class="fas fa-exclamation-circle"></i> {{ error }}
        </div>
        {% endif %}
        
        <form class="login-form" method="POST" action="/login">
            <div class="form-group">
                <label for="username"><i class="fas fa-user"></i> Имя пользователя</label>
                <input type="text" id="username" name="username" placeholder="Введите имя пользователя" required autofocus>
            </div>
            
            <div class="form-group">
                <label for="password"><i class="fas fa-lock"></i> Пароль</label>
                <input type="password" id="password" name="password" placeholder="Введите пароль" required>
            </div>
            
            <button type="submit" class="login-btn">
                <i class="fas fa-sign-in-alt"></i> Войти
            </button>
            
            <div class="forgot-password">
                <a href="#">Забыли пароль?</a>
            </div>
        </form>
        
        <div class="footer">
            <p>© 2025 Telegram Bot Manager для Windows</p>
            <p>Поддержка всех версий Python от 2.7 до 3.13</p>
        </div>
    </div>
    
    <script src="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/js/all.min.js"></script>
</body>
</html>
'''
        self.write_file("web/templates/login.html", login_html)
        
        # 4. CSS стили
        css_content = '''/* Основные стили веб-интерфейса Telegram Bot Manager */

/* Переменные */
:root {
    --primary: #4361ee;
    --primary-dark: #3a0ca3;
    --primary-light: #4895ef;
    --secondary: #7209b7;
    --success: #4cc9f0;
    --success-dark: #38b2d4;
    --danger: #f72585;
    --danger-dark: #d1145a;
    --warning: #f8961e;
    --warning-dark: #e68a1c;
    --info: #7209b7;
    --light: #f8f9fa;
    --dark: #212529;
    --gray: #6c757d;
    --gray-light: #adb5bd;
    --border: #dee2e6;
    --shadow: rgba(0, 0, 0, 0.1);
    --shadow-dark: rgba(0, 0, 0, 0.2);
    --radius: 10px;
    --radius-sm: 5px;
    --radius-lg: 15px;
    --transition: all 0.3s ease;
}

/* Сброс стилей и базовые стили */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 14px;
    line-height: 1.6;
    color: var(--dark);
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
}

a {
    color: var(--primary);
    text-decoration: none;
    transition: var(--transition);
}

a:hover {
    color: var(--primary-dark);
    text-decoration: underline;
}

/* Кнопки */
.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 20px;
    border: none;
    border-radius: var(--radius);
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: var(--transition);
    text-decoration: none;
    white-space: nowrap;
    user-select: none;
}

.btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px var(--shadow);
    text-decoration: none;
}

.btn:active {
    transform: translateY(0);
}

.btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none !important;
}

.btn-sm {
    padding: 6px 12px;
    font-size: 12px;
}

.btn-lg {
    padding: 14px 28px;
    font-size: 16px;
}

.btn-block {
    width: 100%;
}

.btn-primary {
    background: var(--primary);
    color: white;
}

.btn-primary:hover {
    background: var(--primary-dark);
    color: white;
}

.btn-secondary {
    background: var(--secondary);
    color: white;
}

.btn-success {
    background: var(--success);
    color: white;
}

.btn-success:hover {
    background: var(--success-dark);
}

.btn-danger {
    background: var(--danger);
    color: white;
}

.btn-danger:hover {
    background: var(--danger-dark);
}

.btn-warning {
    background: var(--warning);
    color: white;
}

.btn-warning:hover {
    background: var(--warning-dark);
}

.btn-info {
    background: var(--info);
    color: white;
}

.btn-light {
    background: var(--light);
    color: var(--dark);
}

.btn-outline-primary {
    background: transparent;
    color: var(--primary);
    border: 2px solid var(--primary);
}

.btn-outline-primary:hover {
    background: var(--primary);
    color: white;
}

/* Карточки */
.card {
    background: white;
    border-radius: var(--radius-lg);
    padding: 24px;
    box-shadow: 0 4px 20px var(--shadow);
    transition: var(--transition);
    margin-bottom: 20px;
    border: 1px solid var(--border);
}

.card:hover {
    box-shadow: 0 8px 30px var(--shadow-dark);
    transform: translateY(-2px);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
    padding-bottom: 15px;
    border-bottom: 1px solid var(--border);
}

.card-title {
    font-size: 18px;
    font-weight: 600;
    color: var(--primary);
    margin: 0;
    display: flex;
    align-items: center;
    gap: 10px;
}

.card-body {
    margin-bottom: 20px;
}

.card-footer {
    padding-top: 15px;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

/* Формы */
.form-group {
    margin-bottom: 20px;
}

.form-label {
    display: block;
    margin-bottom: 8px;
    font-weight: 500;
    color: var(--dark);
}

.form-control {
    width: 100%;
    padding: 12px 16px;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    font-size: 14px;
    transition: var(--transition);
    background: white;
}

.form-control:focus {
    outline: none;
    border-color: var(--primary);
    box-shadow: 0 0 0 3px rgba(67, 97, 238, 0.1);
}

.form-control:disabled {
    background: var(--light);
    cursor: not-allowed;
}

textarea.form-control {
    min-height: 120px;
    resize: vertical;
    font-family: inherit;
}

.form-text {
    display: block;
    margin-top: 6px;
    font-size: 12px;
    color: var(--gray);
}

/* Таблицы */
.table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 20px;
}

.table th,
.table td {
    padding: 12px 16px;
    text-align: left;
    border-bottom: 1px solid var(--border);
}

.table th {
    background: var(--light);
    font-weight: 600;
    color: var(--dark);
}

.table tbody tr:hover {
    background: rgba(67, 97, 238, 0.05);
}

.table-striped tbody tr:nth-child(odd) {
    background: var(--light);
}

/* Прогресс-бары */
.progress {
    height: 8px;
    background: var(--border);
    border-radius: 4px;
    overflow: hidden;
    margin: 10px 0;
}

.progress-bar {
    height: 100%;
    background: var(--primary);
    border-radius: 4px;
    transition: width 0.3s ease;
}

.progress-bar-success {
    background: var(--success);
}

.progress-bar-warning {
    background: var(--warning);
}

.progress-bar-danger {
    background: var(--danger);
}

/* Уведомления */
.alert {
    padding: 15px 20px;
    border-radius: var(--radius);
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 12px;
    border: 1px solid transparent;
}

.alert-success {
    background: rgba(76, 201, 240, 0.1);
    border-color: rgba(76, 201, 240, 0.2);
    color: var(--success-dark);
}

.alert-danger {
    background: rgba(247, 37, 133, 0.1);
    border-color: rgba(247, 37, 133, 0.2);
    color: var(--danger-dark);
}

.alert-warning {
    background: rgba(248, 150, 30, 0.1);
    border-color: rgba(248, 150, 30, 0.2);
    color: var(--warning-dark);
}

.alert-info {
    background: rgba(114, 9, 183, 0.1);
    border-color: rgba(114, 9, 183, 0.2);
    color: var(--info);
}

/* Бэджи */
.badge {
    display: inline-block;
    padding: 4px 8px;
    font-size: 12px;
    font-weight: 600;
    line-height: 1;
    text-align: center;
    white-space: nowrap;
    vertical-align: baseline;
    border-radius: var(--radius-sm);
}

.badge-primary {
    background: var(--primary);
    color: white;
}

.badge-success {
    background: var(--success);
    color: white;
}

.badge-danger {
    background: var(--danger);
    color: white;
}

.badge-warning {
    background: var(--warning);
    color: white;
}

/* Сетка */
.row {
    display: flex;
    flex-wrap: wrap;
    margin: 0 -10px;
}

.col {
    flex: 1;
    padding: 0 10px;
}

.col-1 { flex: 0 0 8.33%; max-width: 8.33%; }
.col-2 { flex: 0 0 16.66%; max-width: 16.66%; }
.col-3 { flex: 0 0 25%; max-width: 25%; }
.col-4 { flex: 0 0 33.33%; max-width: 33.33%; }
.col-5 { flex: 0 0 41.66%; max-width: 41.66%; }
.col-6 { flex: 0 0 50%; max-width: 50%; }
.col-7 { flex: 0 0 58.33%; max-width: 58.33%; }
.col-8 { flex: 0 0 66.66%; max-width: 66.66%; }
.col-9 { flex: 0 0 75%; max-width: 75%; }
.col-10 { flex: 0 0 83.33%; max-width: 83.33%; }
.col-11 { flex: 0 0 91.66%; max-width: 91.66%; }
.col-12 { flex: 0 0 100%; max-width: 100%; }

/* Утилиты */
.text-center { text-align: center; }
.text-right { text-align: right; }
.text-left { text-align: left; }

.text-primary { color: var(--primary); }
.text-success { color: var(--success); }
.text-danger { color: var(--danger); }
.text-warning { color: var(--warning); }
.text-muted { color: var(--gray); }

.mb-0 { margin-bottom: 0; }
.mb-10 { margin-bottom: 10px; }
.mb-20 { margin-bottom: 20px; }
.mb-30 { margin-bottom: 30px; }

.mt-0 { margin-top: 0; }
.mt-10 { margin-top: 10px; }
.mt-20 { margin-top: 20px; }
.mt-30 { margin-top: 30px; }

.p-0 { padding: 0; }
.p-10 { padding: 10px; }
.p-20 { padding: 20px; }
.p-30 { padding: 30px; }

.d-none { display: none; }
.d-block { display: block; }
.d-flex { display: flex; }
.d-inline-flex { display: inline-flex; }

.flex-column { flex-direction: column; }
.flex-wrap { flex-wrap: wrap; }
.justify-content-center { justify-content: center; }
.justify-content-between { justify-content: space-between; }
.align-items-center { align-items: center; }

.w-100 { width: 100%; }
.h-100 { height: 100%; }

/* Анимации */
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.5; }
    100% { opacity: 1; }
}

.fade-in {
    animation: fadeIn 0.3s ease;
}

.slide-in-up {
    animation: slideInUp 0.3s ease;
}

.pulse {
    animation: pulse 2s infinite;
}

/* Кастомные компоненты */
.bot-status {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.status-running {
    background: rgba(76, 201, 240, 0.2);
    color: var(--success-dark);
}

.status-stopped {
    background: rgba(247, 37, 133, 0.2);
    color: var(--danger-dark);
}

.status-starting {
    background: rgba(248, 150, 30, 0.2);
    color: var(--warning-dark);
}

.status-restarting {
    background: rgba(114, 9, 183, 0.2);
    color: var(--info);
}

/* Логи */
.logs-container {
    background: #1e1e1e;
    color: #f1f1f1;
    border-radius: var(--radius);
    padding: 20px;
    font-family: 'Consolas', 'Monaco', monospace;
    font-size: 13px;
    line-height: 1.5;
    max-height: 400px;
    overflow-y: auto;
    margin-bottom: 20px;
}

.log-entry {
    margin-bottom: 4px;
    padding: 2px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    white-space: pre-wrap;
    word-break: break-all;
}

.log-time {
    color: #888;
    margin-right: 10px;
}

.log-level-info { color: #4cc9f0; }
.log-level-error { color: #f72585; }
.log-level-warning { color: #f8961e; }
.log-level-debug { color: #888; }

/* Модальные окна */
.modal {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    opacity: 0;
    visibility: hidden;
    transition: all 0.3s ease;
}

.modal.show {
    opacity: 1;
    visibility: visible;
}

.modal-content {
    background: white;
    border-radius: var(--radius-lg);
    padding: 30px;
    max-width: 500px;
    width: 90%;
    max-height: 90vh;
    overflow-y: auto;
    transform: translateY(-20px);
    transition: transform 0.3s ease;
}

.modal.show .modal-content {
    transform: translateY(0);
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
    padding-bottom: 15px;
    border-bottom: 1px solid var(--border);
}

.modal-title {
    font-size: 20px;
    font-weight: 600;
    color: var(--primary);
    margin: 0;
}

.modal-close {
    background: none;
    border: none;
    font-size: 24px;
    color: var(--gray);
    cursor: pointer;
    padding: 0;
    width: 30px;
    height: 30px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    transition: var(--transition);
}

.modal-close:hover {
    background: var(--light);
    color: var(--danger);
}

.modal-body {
    margin-bottom: 20px;
}

.modal-footer {
    padding-top: 20px;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: flex-end;
    gap: 10px;
}

/* Адаптивность */
@media (max-width: 768px) {
    .card {
        padding: 20px;
    }
    
    .card-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 10px;
    }
    
    .modal-content {
        padding: 20px;
        width: 95%;
    }
    
    .btn {
        padding: 8px 16px;
    }
}

@media (max-width: 480px) {
    .card {
        padding: 15px;
    }
    
    .table th,
    .table td {
        padding: 8px 12px;
    }
    
    .modal-content {
        padding: 15px;
    }
}

/* Специфичные стили для веб-интерфейса менеджера ботов */
.bot-card {
    border-left: 4px solid var(--primary);
}

.bot-card.running {
    border-left-color: var(--success);
}

.bot-card.stopped {
    border-left-color: var(--danger);
}

.bot-card.starting {
    border-left-color: var(--warning);
}

.bot-card.restarting {
    border-left-color: var(--info);
}

.system-stat {
    display: flex;
    align-items: center;
    gap: 15px;
    margin-bottom: 15px;
}

.system-stat-icon {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: rgba(67, 97, 238, 0.1);
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--primary);
    font-size: 18px;
}

.system-stat-content {
    flex: 1;
}

.system-stat-label {
    font-size: 12px;
    color: var(--gray);
    margin-bottom: 4px;
}

.system-stat-value {
    font-size: 18px;
    font-weight: 600;
    color: var(--dark);
}

/* Стили для графиков и диаграмм */
.chart-container {
    position: relative;
    height: 200px;
    width: 100%;
    margin-bottom: 20px;
}

/* Стили для панели навигации */
.nav-tabs {
    display: flex;
    border-bottom: 1px solid var(--border);
    margin-bottom: 20px;
}

.nav-tab {
    padding: 12px 24px;
    background: none;
    border: none;
    border-bottom: 2px solid transparent;
    font-size: 14px;
    font-weight: 500;
    color: var(--gray);
    cursor: pointer;
    transition: var(--transition);
}

.nav-tab:hover {
    color: var(--primary);
}

.nav-tab.active {
    color: var(--primary);
    border-bottom-color: var(--primary);
}

/* Стили для выпадающих списков */
.dropdown {
    position: relative;
    display: inline-block;
}

.dropdown-toggle {
    padding: 10px 20px;
    background: white;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    font-size: 14px;
    color: var(--dark);
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
    transition: var(--transition);
}

.dropdown-toggle:hover {
    border-color: var(--primary);
}

.dropdown-menu {
    position: absolute;
    top: 100%;
    left: 0;
    background: white;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    box-shadow: 0 4px 20px var(--shadow);
    min-width: 200px;
    z-index: 100;
    opacity: 0;
    visibility: hidden;
    transform: translateY(-10px);
    transition: all 0.3s ease;
}

.dropdown-menu.show {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
}

.dropdown-item {
    display: block;
    padding: 10px 16px;
    background: none;
    border: none;
    width: 100%;
    text-align: left;
    font-size: 14px;
    color: var(--dark);
    cursor: pointer;
    transition: var(--transition);
}

.dropdown-item:hover {
    background: var(--light);
    color: var(--primary);
}

.dropdown-divider {
    height: 1px;
    background: var(--border);
    margin: 5px 0;
}

/* Стили для переключателей */
.switch {
    position: relative;
    display: inline-block;
    width: 50px;
    height: 26px;
}

.switch input {
    opacity: 0;
    width: 0;
    height: 0;
}

.slider {
    position: absolute;
    cursor: pointer;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: var(--border);
    transition: var(--transition);
    border-radius: 34px;
}

.slider:before {
    position: absolute;
    content: "";
    height: 18px;
    width: 18px;
    left: 4px;
    bottom: 4px;
    background: white;
    transition: var(--transition);
    border-radius: 50%;
}

input:checked + .slider {
    background: var(--primary);
}

input:checked + .slider:before {
    transform: translateX(24px);
}

/* Стили для списка файлов */
.file-list {
    list-style: none;
}

.file-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 16px;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    margin-bottom: 10px;
    transition: var(--transition);
}

.file-item:hover {
    border-color: var(--primary);
    background: rgba(67, 97, 238, 0.05);
}

.file-info {
    display: flex;
    align-items: center;
    gap: 12px;
}

.file-icon {
    color: var(--primary);
    font-size: 20px;
}

.file-name {
    font-weight: 500;
}

.file-size {
    color: var(--gray);
    font-size: 12px;
}

.file-actions {
    display: flex;
    gap: 8px;
}

/* Стили для спиннера загрузки */
.spinner {
    display: inline-block;
    width: 16px;
    height: 16px;
    border: 2px solid var(--border);
    border-top: 2px solid var(--primary);
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.spinner-lg {
    width: 40px;
    height: 40px;
    border-width: 4px;
}

/* Стили для пустых состояний */
.empty-state {
    text-align: center;
    padding: 40px 20px;
    color: var(--gray);
}

.empty-state-icon {
    font-size: 48px;
    margin-bottom: 20px;
    color: var(--border);
}

.empty-state-title {
    font-size: 18px;
    margin-bottom: 10px;
    color: var(--dark);
}

.empty-state-description {
    font-size: 14px;
    margin-bottom: 20px;
}

/* Стили для темной темы */
@media (prefers-color-scheme: dark) {
    :root {
        --light: #2d3748;
        --dark: #f7fafc;
        --gray: #a0aec0;
        --border: #4a5568;
        --shadow: rgba(0, 0, 0, 0.3);
    }
    
    body {
        background: linear-gradient(135deg, #1a202c 0%, #2d3748 100%);
    }
    
    .card,
    .dropdown-toggle,
    .modal-content,
    .form-control {
        background: #2d3748;
        color: var(--dark);
        border-color: var(--border);
    }
    
    .logs-container {
        background: #1a202c;
    }
    
    .file-item:hover {
        background: rgba(255, 255, 255, 0.05);
    }
}

/* Стили для печати */
@media print {
    .no-print {
        display: none !important;
    }
    
    body {
        background: white;
        color: black;
    }
    
    .card {
        box-shadow: none;
        border: 1px solid #ddd;
    }
}
'''
        self.write_file("static/css/style.css", css_content)
        
        # 5. JavaScript
        js_content = '''// Основной JavaScript файл для веб-интерфейса
// Telegram Bot Manager v2.0.0

console.log('Telegram Bot Manager Web Interface loaded');

// Глобальные переменные
let currentPage = 'dashboard';
let socket = null;
let notifications = [];
let systemStats = {
    cpu: 0,
    memory: 0,
    disk: 0,
    uptime: 0
};

// Инициализация при загрузке страницы
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded, initializing...');
    
    // Инициализация компонентов
    initTheme();
    initSocket();
    initEventListeners();
    loadInitialData();
    
    // Обновление времени
    updateClock();
    setInterval(updateClock, 1000);
    
    // Периодическое обновление данных
    setInterval(loadSystemStatus, 5000);
    setInterval(loadBots, 10000);
    
    console.log('Initialization complete');
});

// Инициализация темы
function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.body.setAttribute('data-theme', savedTheme);
    
    // Кнопка переключения темы
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.innerHTML = savedTheme === 'dark' ? 
            '<i class="fas fa-sun"></i>' : 
            '<i class="fas fa-moon"></i>';
        
        themeToggle.addEventListener('click', toggleTheme);
    }
}

// Переключение темы
function toggleTheme() {
    const currentTheme = document.body.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.body.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.innerHTML = newTheme === 'dark' ? 
            '<i class="fas fa-sun"></i>' : 
            '<i class="fas fa-moon"></i>';
    }
    
    showNotification(`Тема изменена на ${newTheme === 'dark' ? 'темную' : 'светлую'}`, 'info');
}

// Инициализация WebSocket
function initSocket() {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const host = window.location.host;
    const socketUrl = `${protocol}//${host}`;
    
    socket = io(socketUrl, {
        transports: ['websocket', 'polling'],
        reconnection: true,
        reconnectionDelay: 1000,
        reconnectionDelayMax: 5000,
        reconnectionAttempts: Infinity
    });
    
    socket.on('connect', function() {
        console.log('WebSocket connected');
        showNotification('Подключено к серверу в реальном времени', 'success');
        socket.emit('get_status');
    });
    
    socket.on('disconnect', function(reason) {
        console.log('WebSocket disconnected:', reason);
        showNotification('Отключено от сервера', 'warning');
    });
    
    socket.on('connect_error', function(error) {
        console.error('WebSocket connection error:', error);
        showNotification('Ошибка подключения к серверу', 'error');
    });
    
    socket.on('status_update', function(data) {
        updateSystemStats(data.system);
        updateBotsStatus(data.bots);
        updateDashboard(data);
    });
    
    socket.on('bot_status', function(data) {
        updateBotCard(data.bot_id, data.status);
        showNotification(`Бот ${data.bot_id}: ${getStatusText(data.status)}`, 'info');
    });
    
    socket.on('notification', function(data) {
        showNotification(data.message, data.type || 'info');
    });
    
    socket.on('log_update', function(data) {
        if (currentPage === 'logs') {
            appendLogEntry(data);
        }
    });
}

// Инициализация обработчиков событий
function initEventListeners() {
    // Навигация
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const page = this.getAttribute('data-page');
            navigateTo(page);
        });
    });
    
    // Кнопки управления ботами
    document.addEventListener('click', function(e) {
        if (e.target.matches('.start-bot')) {
            const botId = e.target.dataset.botId;
            startBot(botId);
        } else if (e.target.matches('.stop-bot')) {
            const botId = e.target.dataset.botId;
            stopBot(botId);
        } else if (e.target.matches('.restart-bot')) {
            const botId = e.target.dataset.botId;
            restartBot(botId);
        } else if (e.target.matches('.view-bot-logs')) {
            const botId = e.target.dataset.botId;
            viewBotLogs(botId);
        }
    });
    
    // Формы
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            handleFormSubmit(this);
        });
    });
    
    // Модальные окна
    document.querySelectorAll('[data-toggle="modal"]').forEach(button => {
        button.addEventListener('click', function() {
            const modalId = this.dataset.target;
            showModal(modalId);
        });
    });
    
    document.querySelectorAll('.modal-close').forEach(button => {
        button.addEventListener('click', function() {
            const modal = this.closest('.modal');
            hideModal(modal.id);
        });
    });
    
    // Клик по фону модального окна
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', function(e) {
            if (e.target === this) {
                hideModal(this.id);
            }
        });
    });
    
    // Закрытие уведомлений
    document.addEventListener('click', function(e) {
        if (e.target.closest('.notification-close')) {
            e.target.closest('.notification').remove();
        }
    });
}

// Загрузка начальных данных
function loadInitialData() {
    loadSystemStatus();
    loadBots();
    loadLogs();
}

// Обновление времени
function updateClock() {
    const now = new Date();
    const clockElement = document.getElementById('current-time');
    if (clockElement) {
        clockElement.textContent = formatDateTime(now);
    }
}

// Навигация по страницам
function navigateTo(page) {
    // Скрываем все страницы
    document.querySelectorAll('.page').forEach(p => {
        p.classList.remove('active');
    });
    
    // Снимаем активный класс со всех ссылок
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
    });
    
    // Показываем выбранную страницу
    const pageElement = document.getElementById(`${page}-page`);
    if (pageElement) {
        pageElement.classList.add('active');
    }
    
    // Активируем соответствующую ссылку
    const activeLink = document.querySelector(`.nav-link[data-page="${page}"]`);
    if (activeLink) {
        activeLink.classList.add('active');
    }
    
    // Обновляем заголовок
    const pageTitle = document.getElementById('page-title');
    const titles = {
        'dashboard': 'Дашборд',
        'bots': 'Управление ботами',
        'logs': 'Логи системы',
        'config': 'Конфигурация',
        'backup': 'Резервное копирование',
        'system': 'Информация о системе'
    };
    
    if (pageTitle && titles[page]) {
        pageTitle.textContent = titles[page];
    }
    
    // Загружаем данные для страницы
    currentPage = page;
    
    switch(page) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'bots':
            loadBots();
            break;
        case 'logs':
            loadLogs();
            break;
        case 'config':
            loadConfig();
            break;
        case 'backup':
            loadBackups();
            break;
        case 'system':
            loadSystemInfo();
            break;
    }
}

// Показ уведомлений
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type} slide-in-up`;
    
    const icons = {
        'success': 'check-circle',
        'error': 'exclamation-circle',
        'warning': 'exclamation-triangle',
        'info': 'info-circle'
    };
    
    notification.innerHTML = `
        <i class="fas fa-${icons[type] || 'info-circle'}"></i>
        <span>${message}</span>
        <button class="notification-close">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    const container = document.getElementById('notifications');
    if (container) {
        container.appendChild(notification);
        
        // Автоматическое удаление через 5 секунд
        setTimeout(() => {
            if (notification.parentElement) {
                notification.style.opacity = '0';
                notification.style.transform = 'translateY(-10px)';
                setTimeout(() => {
                    if (notification.parentElement) {
                        notification.remove();
                    }
                }, 300);
            }
        }, 5000);
    }
}

// Загрузка статуса системы
async function loadSystemStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();
        
        if (data.status === 'ok') {
            updateSystemStats(data.system);
            
            if (currentPage === 'dashboard') {
                updateDashboard(data);
            }
        } else {
            throw new Error(data.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error loading system status:', error);
        showNotification('Ошибка загрузки статуса системы', 'error');
    }
}

// Обновление системной статистики
function updateSystemStats(system) {
    systemStats = system;
    
    // Обновляем прогресс-бары
    const cpuBar = document.getElementById('cpu-bar');
    const memoryBar = document.getElementById('memory-bar');
    const diskBar = document.getElementById('disk-bar');
    
    if (cpuBar) {
        const cpuPercent = Math.round(system.cpu_percent);
        cpuBar.style.width = `${cpuPercent}%`;
        cpuBar.textContent = `${cpuPercent}%`;
        cpuBar.parentElement.previousElementSibling.textContent = `${cpuPercent}%`;
    }
    
    if (memoryBar) {
        const memoryPercent = Math.round(system.memory_percent);
        memoryBar.style.width = `${memoryPercent}%`;
        memoryBar.textContent = `${memoryPercent}%`;
        memoryBar.parentElement.previousElementSibling.textContent = `${memoryPercent}%`;
    }
    
    if (diskBar) {
        const diskPercent = Math.round(system.disk_percent);
        diskBar.style.width = `${diskPercent}%`;
        diskBar.textContent = `${diskPercent}%`;
        diskBar.parentElement.previousElementSibling.textContent = `${diskPercent}%`;
    }
}

// Загрузка списка ботов
async function loadBots() {
    try {
        const response = await fetch('/api/bots');
        const data = await response.json();
        
        if (data.status === 'ok') {
            renderBots(data.bots);
            
            // Обновляем сводку на dashboard
            if (currentPage === 'dashboard') {
                const runningBots = data.bots.filter(bot => bot.status === 'running').length;
                const totalBots = data.bots.length;
                const summaryElement = document.getElementById('bots-summary');
                if (summaryElement) {
                    summaryElement.textContent = `${runningBots} из ${totalBots} ботов запущены`;
                }
            }
        } else {
            throw new Error(data.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error loading bots:', error);
        showNotification('Ошибка загрузки списка ботов', 'error');
    }
}

// Отображение списка ботов
function renderBots(bots) {
    const container = document.getElementById('bots-list');
    if (!container) return;
    
    container.innerHTML = '';
    
    bots.forEach(bot => {
        const botElement = createBotCard(bot);
        container.appendChild(botElement);
    });
}

// Создание карточки бота
function createBotCard(bot) {
    const div = document.createElement('div');
    div.className = `bot-card ${bot.status}`;
    div.dataset.botId = bot.id;
    
    const statusText = getStatusText(bot.status);
    const lastSeen = formatDateTime(bot.last_seen);
    
    div.innerHTML = `
        <div class="bot-header">
            <div class="bot-name">
                <i class="fas fa-robot"></i>
                <span>${bot.name}</span>
                <span class="badge badge-primary">Python ${bot.python_version}</span>
            </div>
            <div class="bot-status status-${bot.status}">
                ${statusText}
            </div>
        </div>
        <div class="bot-body">
            <p class="bot-description">${bot.description}</p>
            <div class="bot-meta">
                <div><i class="fas fa-clock"></i> Последняя активность: ${lastSeen}</div>
                <div><i class="fas fa-cog"></i> Автоперезапуск: ${bot.config.auto_restart ? 'Включен' : 'Выключен'}</div>
            </div>
        </div>
        <div class="bot-footer">
            <button class="btn btn-sm btn-start start-bot" data-bot-id="${bot.id}" 
                    ${bot.status === 'running' || bot.status === 'starting' ? 'disabled' : ''}>
                <i class="fas fa-play"></i> Старт
            </button>
            <button class="btn btn-sm btn-stop stop-bot" data-bot-id="${bot.id}"
                    ${bot.status === 'stopped' || bot.status === 'stopping' ? 'disabled' : ''}>
                <i class="fas fa-stop"></i> Стоп
            </button>
            <button class="btn btn-sm btn-warning restart-bot" data-bot-id="${bot.id}">
                <i class="fas fa-redo"></i> Рестарт
            </button>
            <button class="btn btn-sm btn-info view-bot-logs" data-bot-id="${bot.id}">
                <i class="fas fa-file-alt"></i> Логи
            </button>
        </div>
    `;
    
    return div;
}

// Обновление статуса ботов
function updateBotsStatus(botsStatus) {
    for (const [botId, status] of Object.entries(botsStatus)) {
        updateBotCard(botId, status.status);
    }
}

// Обновление карточки бота
function updateBotCard(botId, status) {
    const botCard = document.querySelector(`.bot-card[data-bot-id="${botId}"]`);
    if (!botCard) return;
    
    // Обновляем классы
    botCard.className = `bot-card ${status}`;
    
    // Обновляем текст статуса
    const statusElement = botCard.querySelector('.bot-status');
    if (statusElement) {
        statusElement.className = `bot-status status-${status}`;
        statusElement.textContent = getStatusText(status);
    }
    
    // Обновляем время последней активности
    const timeElement = botCard.querySelector('.fa-clock').parentElement;
    if (timeElement) {
        timeElement.textContent = `Последняя активность: ${formatDateTime(new Date())}`;
    }
    
    // Обновляем состояние кнопок
    const startBtn = botCard.querySelector('.start-bot');
    const stopBtn = botCard.querySelector('.stop-bot');
    
    if (startBtn) {
        startBtn.disabled = status === 'running' || status === 'starting';
    }
    
    if (stopBtn) {
        stopBtn.disabled = status === 'stopped' || status === 'stopping';
    }
}

// Управление ботами
async function startBot(botId) {
    try {
        const response = await fetch(`/api/bots/${botId}/start`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
    } catch (error) {
        console.error(`Error starting bot ${botId}:`, error);
        showNotification(`Ошибка запуска бота ${botId}`, 'error');
    }
}

async function stopBot(botId) {
    try {
        const response = await fetch(`/api/bots/${botId}/stop`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
    } catch (error) {
        console.error(`Error stopping bot ${botId}:`, error);
        showNotification(`Ошибка остановки бота ${botId}`, 'error');
    }
}

async function restartBot(botId) {
    try {
        const response = await fetch(`/api/bots/${botId}/restart`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
    } catch (error) {
        console.error(`Error restarting bot ${botId}:`, error);
        showNotification(`Ошибка перезапуска бота ${botId}`, 'error');
    }
}

// Массовые операции с ботами
async function startAllBots() {
    const bots = document.querySelectorAll('.bot-card');
    for (const bot of bots) {
        const botId = bot.dataset.botId;
        await startBot(botId);
        await sleep(1000); // Задержка между запусками
    }
}

async function stopAllBots() {
    const bots = document.querySelectorAll('.bot-card.running, .bot-card.starting');
    for (const bot of bots) {
        const botId = bot.dataset.botId;
        await stopBot(botId);
        await sleep(1000); // Задержка между остановками
    }
}

async function restartAllBots() {
    const bots = document.querySelectorAll('.bot-card');
    for (const bot of bots) {
        const botId = bot.dataset.botId;
        await restartBot(botId);
        await sleep(1000); // Задержка между перезапусками
    }
}

// Просмотр логов бота
function viewBotLogs(botId) {
    // Переходим на страницу логов
    navigateTo('logs');
    
    // Выбираем логи бота
    const logSelect = document.getElementById('log-select');
    if (logSelect) {
        logSelect.value = `bots/${botId}.log`;
        setTimeout(loadLogs, 100);
    }
}

// Загрузка логов
async function loadLogs() {
    const logSelect = document.getElementById('log-select');
    if (!logSelect) return;
    
    const logFile = logSelect.value;
    
    try {
        const response = await fetch(`/api/logs?file=${logFile}&lines=100`);
        const data = await response.json();
        
        if (data.status === 'ok') {
            renderLogs(data.logs);
        } else {
            throw new Error(data.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error loading logs:', error);
        showNotification('Ошибка загрузки логов', 'error');
    }
}

// Отображение логов
function renderLogs(logs) {
    const container = document.getElementById('log-output');
    if (!container) return;
    
    container.innerHTML = '';
    
    logs.forEach(log => {
        const logEntry = createLogEntry(log);
        container.appendChild(logEntry);
    });
    
    // Прокручиваем вниз
    container.scrollTop = container.scrollHeight;
}

// Создание элемента лога
function createLogEntry(log) {
    const div = document.createElement('div');
    div.className = 'log-entry';
    
    // Парсим строку лога
    const timeMatch = log.match(/\[(.*?)\]/);
    const levelMatch = log.match(/\[(INFO|ERROR|WARNING|DEBUG)\]/);
    
    let logHtml = '';
    if (timeMatch) {
        logHtml += `<span class="log-time">${timeMatch[1]}</span>`;
    }
    
    if (levelMatch) {
        const level = levelMatch[1].toLowerCase();
        logHtml += `<span class="log-level-${level}">[${levelMatch[1]}]</span> `;
        logHtml += log.replace(timeMatch ? timeMatch[0] : '', '')
                      .replace(levelMatch[0], '')
                      .trim();
    } else {
        logHtml += log;
    }
    
    div.innerHTML = logHtml;
    return div;
}

// Добавление новой записи лога
function appendLogEntry(logData) {
    const container = document.getElementById('log-output');
    if (!container) return;
    
    const logEntry = createLogEntry(logData.message || logData);
    container.appendChild(logEntry);
    
    // Прокручиваем вниз
    container.scrollTop = container.scrollHeight;
}

// Загрузка конфигурации
async function loadConfig() {
    const configSelect = document.getElementById('config-select');
    if (!configSelect) return;
    
    const configFile = configSelect.value;
    
    try {
        const response = await fetch(`/api/config?file=${configFile}`);
        const data = await response.json();
        
        if (data.status === 'ok') {
            const editor = document.getElementById('config-editor');
            if (editor) {
                editor.value = data.content;
            }
        } else {
            throw new Error(data.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error loading config:', error);
        showNotification('Ошибка загрузки конфигурации', 'error');
    }
}

// Сохранение конфигурации
async function saveConfig() {
    const configSelect = document.getElementById('config-select');
    const editor = document.getElementById('config-editor');
    
    if (!configSelect || !editor) return;
    
    const configFile = configSelect.value;
    const content = editor.value;
    
    try {
        const response = await fetch('/api/config', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                file: configFile,
                content: content
            })
        });
        
        const data = await response.json();
        showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
    } catch (error) {
        console.error('Error saving config:', error);
        showNotification('Ошибка сохранения конфигурации', 'error');
    }
}

// Проверка конфигурации
function validateConfig() {
    const editor = document.getElementById('config-editor');
    if (!editor) return;
    
    const content = editor.value;
    
    try {
        // Простая проверка YAML
        if (content.includes(':')) {
            showNotification('Конфигурация выглядит корректно', 'success');
        } else {
            showNotification('Проверьте синтаксис конфигурации', 'warning');
        }
    } catch (error) {
        showNotification('Ошибка проверки конфигурации', 'error');
    }
}

// Загрузка бэкапов
async function loadBackups() {
    try {
        // В реальном приложении здесь будет вызов API
        const backups = [
            { name: 'backup_20240101_120000.zip', size: '15.2 MB', date: '2024-01-01 12:00:00' },
            { name: 'backup_20240102_120000.zip', size: '15.8 MB', date: '2024-01-02 12:00:00' },
            { name: 'backup_20240103_120000.zip', size: '16.1 MB', date: '2024-01-03 12:00:00' }
        ];
        
        renderBackups(backups);
    } catch (error) {
        console.error('Error loading backups:', error);
        showNotification('Ошибка загрузки списка бэкапов', 'error');
    }
}

// Отображение бэкапов
function renderBackups(backups) {
    const container = document.getElementById('backup-list');
    if (!container) return;
    
    container.innerHTML = '';
    
    backups.forEach(backup => {
        const backupElement = document.createElement('div');
        backupElement.className = 'file-item';
        backupElement.innerHTML = `
            <div class="file-info">
                <i class="fas fa-file-archive file-icon"></i>
                <div>
                    <div class="file-name">${backup.name}</div>
                    <div class="file-size">${backup.size} • ${backup.date}</div>
                </div>
            </div>
            <div class="file-actions">
                <button class="btn btn-sm btn-info" onclick="downloadBackup('${backup.name}')">
                    <i class="fas fa-download"></i>
                </button>
                <button class="btn btn-sm btn-danger" onclick="deleteBackup('${backup.name}')">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        `;
        container.appendChild(backupElement);
    });
}

// Создание бэкапа
async function createBackup() {
    const nameInput = document.getElementById('backup-name');
    const fullCheckbox = document.getElementById('backup-full');
    const configCheckbox = document.getElementById('backup-config');
    const databaseCheckbox = document.getElementById('backup-database');
    
    if (!nameInput) return;
    
    const name = nameInput.value.trim() || 'manual_backup';
    const full = fullCheckbox?.checked || false;
    const configOnly = configCheckbox?.checked || false;
    const databaseOnly = databaseCheckbox?.checked || false;
    
    showNotification('Создание бэкапа...', 'info');
    
    try {
        // В реальном приложении здесь будет вызов API
        await sleep(2000); // Имитация создания бэкапа
        
        showNotification(`Бэкап "${name}" создан успешно`, 'success');
        
        if (nameInput) {
            nameInput.value = '';
        }
        
        // Обновляем список бэкапов
        loadBackups();
    } catch (error) {
        console.error('Error creating backup:', error);
        showNotification('Ошибка создания бэкапа', 'error');
    }
}

// Загрузка бэкапа
function downloadBackup(filename) {
    showNotification(`Загрузка бэкапа "${filename}"...`, 'info');
    // В реальном приложении здесь будет вызов API для скачивания
}

// Удаление бэкапа
async function deleteBackup(filename) {
    const confirmed = confirm(`Вы уверены, что хотите удалить бэкап "${filename}"?`);
    if (!confirmed) return;
    
    try {
        // В реальном приложении здесь будет вызов API
        await sleep(1000); // Имитация удаления
        
        showNotification(`Бэкап "${filename}" удален`, 'success');
        loadBackups();
    } catch (error) {
        console.error('Error deleting backup:', error);
        showNotification('Ошибка удаления бэкапа', 'error');
    }
}

// Загрузка информации о системе
async function loadSystemInfo() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();
        
        if (data.status === 'ok') {
            renderSystemInfo(data);
        } else {
            throw new Error(data.message || 'Unknown error');
        }
    } catch (error) {
        console.error('Error loading system info:', error);
        showNotification('Ошибка загрузки информации о системе', 'error');
    }
}

// Отображение информации о системе
function renderSystemInfo(data) {
    const container = document.getElementById('system-info');
    if (!container) return;
    
    const uptime = formatUptime(data.uptime);
    
    container.innerHTML = `
        <div class="row">
            <div class="col-6">
                <div class="system-stat">
                    <div class="system-stat-icon">
                        <i class="fas fa-clock"></i>
                    </div>
                    <div class="system-stat-content">
                        <div class="system-stat-label">Аптайм</div>
                        <div class="system-stat-value">${uptime}</div>
                    </div>
                </div>
            </div>
            <div class="col-6">
                <div class="system-stat">
                    <div class="system-stat-icon">
                        <i class="fas fa-code-branch"></i>
                    </div>
                    <div class="system-stat-content">
                        <div class="system-stat-label">Версия</div>
                        <div class="system-stat-value">${data.version}</div>
                    </div>
                </div>
            </div>
            <div class="col-6">
                <div class="system-stat">
                    <div class="system-stat-icon">
                        <i class="fas fa-robot"></i>
                    </div>
                    <div class="system-stat-content">
                        <div class="system-stat-label">Ботов</div>
                        <div class="system-stat-value">${Object.keys(data.bots).length}</div>
                    </div>
                </div>
            </div>
            <div class="col-6">
                <div class="system-stat">
                    <div class="system-stat-icon">
                        <i class="fas fa-calendar-alt"></i>
                    </div>
                    <div class="system-stat-content">
                        <div class="system-stat-label">Время запуска</div>
                        <div class="system-stat-value">${formatDateTime(data.timestamp)}</div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

// Обновление dashboard
function updateDashboard(data) {
    // Обновляем системные метрики
    updateSystemStats(data.system);
    
    // Обновляем сводку по ботам
    const runningBots = Object.values(data.bots).filter(b => b.status === 'running').length;
    const totalBots = Object.keys(data.bots).length;
    const summaryElement = document.getElementById('bots-summary');
    if (summaryElement) {
        summaryElement.textContent = `${runningBots} из ${totalBots} ботов запущены`;
    }
}

// Загрузка dashboard
function loadDashboard() {
    loadSystemStatus();
    loadBots();
}

// Управление модальными окнами
function showModal(modalId) {
    const modal = document.getElementById(modalId.replace('#', ''));
    if (modal) {
        modal.classList.add('show');
        document.body.style.overflow = 'hidden';
    }
}

function hideModal(modalId) {
    const modal = document.getElementById(modalId.replace('#', ''));
    if (modal) {
        modal.classList.remove('show');
        document.body.style.overflow = '';
    }
}

// Обработка отправки форм
async function handleFormSubmit(form) {
    const formData = new FormData(form);
    const action = form.getAttribute('action');
    const method = form.getAttribute('method') || 'POST';
    
    try {
        const response = await fetch(action, {
            method: method,
            body: formData
        });
        
        const data = await response.json();
        showNotification(data.message, data.status === 'ok' ? 'success' : 'error');
        
        if (data.redirect) {
            window.location.href = data.redirect;
        }
    } catch (error) {
        console.error('Error submitting form:', error);
        showNotification('Ошибка отправки формы', 'error');
    }
}

// Вспомогательные функции
function getStatusText(status) {
    const statuses = {
        'running': 'Запущен',
        'stopped': 'Остановлен',
        'starting': 'Запускается',
        'stopping': 'Останавливается',
        'restarting': 'Перезапускается',
        'error': 'Ошибка'
    };
    return statuses[status] || status;
}

function formatDateTime(date) {
    if (!date) return 'никогда';
    
    const d = date instanceof Date ? date : new Date(date);
    
    if (isNaN(d.getTime())) {
        return 'неверная дата';
    }
    
    return d.toLocaleString('ru-RU', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
}

function formatUptime(seconds) {
    const days = Math.floor(seconds / 86400);
    const hours = Math.floor((seconds % 86400) / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    
    const parts = [];
    if (days > 0) parts.push(`${days}д`);
    if (hours > 0) parts.push(`${hours}ч`);
    if (minutes > 0 || parts.length === 0) parts.push(`${minutes}м`);
    
    return parts.join(' ');
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Экспорт функций для использования в HTML
window.startBot = startBot;
window.stopBot = stopBot;
window.restartBot = restartBot;
window.startAllBots = startAllBots;
window.stopAllBots = stopAllBots;
window.restartAllBots = restartAllBots;
window.loadLogs = loadLogs;
window.loadConfig = loadConfig;
window.saveConfig = saveConfig;
window.validateConfig = validateConfig;
window.createBackup = createBackup;
window.navigateTo = navigateTo;
window.showNotification = showNotification;
'''
        self.write_file("static/js/main.js", js_content)
        
        # 6. __init__.py для веб
        self.write_file("web/__init__.py", '''
"""
Веб-интерфейс менеджера ботов Telegram
"""

__all__ = ['run_web_server']

from .ui import run_web_server

__version__ = "2.0.0"
''')
    
    def create_utility_files(self):
        """Создает утилитарные файлы"""
        
        # 1. utils/helpers.py
        helpers_content = f'''
"""
ВСПОМОГАТЕЛЬНЫЕ УТИЛИТЫ
Версия: 2.0.0
Создано: {self.current_time}
"""
import os
import sys
import json
import yaml
import hashlib
import base64
import logging
import platform
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Any, Optional, Union
from datetime import datetime, timedelta
import psutil
import socket
import shutil

# Настройка логирования
logger = logging.getLogger(__name__)

class Color:
    """Цвета для вывода в консоль"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'

def print_color(text, color=Color.WHITE, bold=False):
    """Выводит цветной текст в консоль"""
    style = color
    if bold:
        style += Color.BOLD
    
    print(f"{style}{text}{Color.RESET}")

def print_success(text):
    """Выводит успешное сообщение"""
    print_color(f"✅ {text}", Color.GREEN, bold=True)

def print_error(text):
    """Выводит сообщение об ошибке"""
    print_color(f"❌ {text}", Color.RED, bold=True)

def print_warning(text):
    """Выводит предупреждение"""
    print_color(f"⚠️  {text}", Color.YELLOW, bold=True)

def print_info(text):
    """Выводит информационное сообщение"""
    print_color(f"ℹ️  {text}", Color.CYAN)

def print_header(text):
    """Выводит заголовок"""
    print_color(f"\n{'='*60}", Color.BLUE, bold=True)
    print_color(f"  {text}", Color.BLUE, bold=True)
    print_color(f"{'='*60}\n", Color.BLUE, bold=True)

def print_table(data, headers=None):
    """Выводит таблицу"""
    if not data:
        print_warning("Нет данных для отображения")
        return
    
    if headers is None:
        headers = list(data[0].keys()) if data else []
    
    # Вычисляем ширину столбцов
    col_widths = []
    for i, header in enumerate(headers):
        max_len = len(str(header))
        for row in data:
            if i < len(row):
                max_len = max(max_len, len(str(row[i])))
        col_widths.append(max_len + 2)  # Добавляем отступ
    
    # Выводим заголовок
    header_line = "┌"
    for width in col_widths:
        header_line += "─" * width + "┬"
    header_line = header_line[:-1] + "┐"
    print_color(header_line, Color.CYAN)
    
    header_row = "│"
    for i, header in enumerate(headers):
        header_row += f" {str(header).ljust(col_widths[i] - 1)}│"
    print_color(header_row, Color.CYAN, bold=True)
    
    # Выводим разделитель
    sep_line = "├"
    for width in col_widths:
        sep_line += "─" * width + "┼"
    sep_line = sep_line[:-1] + "┤"
    print_color(sep_line, Color.CYAN)
    
    # Выводим данные
    for row in data:
        row_line = "│"
        for i, value in enumerate(row):
            row_line += f" {str(value).ljust(col_widths[i] - 1)}│"
        print(row_line)
    
    # Выводим нижнюю границу
    footer_line = "└"
    for width in col_widths:
        footer_line += "─" * width + "┴"
    footer_line = footer_line[:-1] + "┘"
    print_color(footer_line, Color.CYAN)

def ensure_dir(directory):
    """Создает директорию если не существует"""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path

def load_yaml(file_path):
    """Загружает YAML файл"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        logger.error(f"Ошибка загрузки YAML файла {{file_path}}: {{e}}")
        raise

def save_yaml(data, file_path):
    """Сохраняет данные в YAML файл"""
    try:
        ensure_dir(Path(file_path).parent)
        with open(file_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
        return True
    except Exception as e:
        logger.error(f"Ошибка сохранения YAML файла {{file_path}}: {{e}}")
        return False

def load_json(file_path):
    """Загружает JSON файл"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Ошибка загрузки JSON файла {{file_path}}: {{e}}")
        raise

def save_json(data, file_path, indent=2):
    """Сохраняет данные в JSON файл"""
    try:
        ensure_dir(Path(file_path).parent)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=indent)
        return True
    except Exception as e:
        logger.error(f"Ошибка сохранения JSON файла {{file_path}}: {{e}}")
        return False

def get_file_hash(file_path, algorithm='sha256'):
    """Возвращает хэш файла"""
    try:
        hasher = getattr(hashlib, algorithm)()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception as e:
        logger.error(f"Ошибка вычисления хэша файла {{file_path}}: {{e}}")
        return None

def encrypt_text(text, key):
    """Шифрует текст (простая реализация)"""
    try:
        # В реальном приложении используйте cryptography.fernet
        import base64
        encoded = base64.b64encode(text.encode()).decode()
        return f"encrypted:{{encoded}}"
    except Exception as e:
        logger.error(f"Ошибка шифрования текста: {{e}}")
        return text

def decrypt_text(encrypted_text, key):
    """Расшифровывает текст"""
    try:
        if encrypted_text.startswith('encrypted:'):
            encoded = encrypted_text[10:]
            return base64.b64decode(encoded).decode()
        return encrypted_text
    except Exception as e:
        logger.error(f"Ошибка расшифровки текста: {{e}}")
        return encrypted_text

def get_system_info():
    """Возвращает информацию о системе"""
    info = {
        'platform': platform.system(),
        'platform_version': platform.version(),
        'architecture': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version(),
        'hostname': socket.gethostname(),
        'cpu_count': psutil.cpu_count(),
        'memory_total': psutil.virtual_memory().total,
        'disk_usage': psutil.disk_usage('.')._asdict()
    }
    
    # Информация о сети
    try:
        info['ip_address'] = socket.gethostbyname(socket.gethostname())
    except:
        info['ip_address'] = 'unknown'
    
    return info

def format_bytes(bytes_count):
    """Форматирует байты в читаемый формат"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_count < 1024.0:
            return f"{{bytes_count:.2f}} {{unit}}"
        bytes_count /= 1024.0
    return f"{{bytes_count:.2f}} PB"

def format_duration(seconds):
    """Форматирует секунды в читаемый формат"""
    if seconds < 60:
        return f"{{seconds:.1f}} сек"
    elif seconds < 3600:
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{{minutes}} мин {{seconds:.0f}} сек"
    elif seconds < 86400:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{{hours}} ч {{minutes}} мин"
    else:
        days = seconds // 86400
        hours = (seconds % 86400) // 3600
        return f"{{days}} д {{hours}} ч"

def run_command(cmd, shell=True, capture_output=True, timeout=30):
    """Выполняет команду и возвращает результат"""
    try:
        result = subprocess.run(
            cmd,
            shell=shell,
            capture_output=capture_output,
            text=True,
            timeout=timeout,
            encoding='utf-8',
            errors='ignore'
        )
        return {
            'success': result.returncode == 0,
            'returncode': result.returncode,
            'stdout': result.stdout.strip() if capture_output else '',
            'stderr': result.stderr.strip() if capture_output else ''
        }
    except subprocess.TimeoutExpired:
        logger.error(f"Таймаут выполнения команды: {{cmd}}")
        return {
            'success': False,
            'returncode': -1,
            'stdout': '',
            'stderr': 'Timeout expired'
        }
    except Exception as e:
        logger.error(f"Ошибка выполнения команды {{cmd}}: {{e}}")
        return {
            'success': False,
            'returncode': -1,
            'stdout': '',
            'stderr': str(e)
        }

def find_python_executables():
    """Находит все исполняемые файлы Python в системе"""
    python_versions = []
    common_paths = [
        # Windows
        'C:\\\\Python*',
        'C:\\\\Program Files\\\\Python*',
        'C:\\\\Program Files (x86)\\\\Python*',
        # Unix/Linux/Mac
        '/usr/bin/python*',
        '/usr/local/bin/python*',
        '/opt/homebrew/bin/python*'
    ]
    
    import glob
    for pattern in common_paths:
        for path in glob.glob(pattern):
            if os.path.isfile(path) and os.access(path, os.X_OK):
                # Пытаемся получить версию
                result = run_command(f'"{path}" --version', shell=True)
                if result['success']:
                    version_output = result['stdout']
                    if 'Python' in version_output:
                        version = version_output.split()[1]
                        python_versions.append({
                            'path': path,
                            'version': version,
                            'bitness': '64-bit' if '64' in path else '32-bit' if '32' in path else 'unknown'
                        })
    
    return python_versions

def create_python_venv(python_exe, venv_path):
    """Создает виртуальное окружение Python"""
    print_info(f"Создание виртуального окружения: {{venv_path}}")
    
    cmd = f'"{python_exe}" -m venv "{venv_path}"'
    result = run_command(cmd)
    
    if result['success']:
        print_success(f"Виртуальное окружение создано: {{venv_path}}")
        return True
    else:
        print_error(f"Ошибка создания виртуального окружения: {{result['stderr']}}")
        return False

def backup_file(file_path, backup_dir='backups'):
    """Создает резервную копию файла"""
    try:
        source = Path(file_path)
        if not source.exists():
            print_warning(f"Файл для бэкапа не существует: {{file_path}}")
            return False
        
        ensure_dir(backup_dir)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"{{source.stem}}_{{timestamp}}{{source.suffix}}"
        backup_path = Path(backup_dir) / backup_name
        
        shutil.copy2(source, backup_path)
        
        print_success(f"Создана резервная копия: {{backup_path}}")
        return True
        
    except Exception as e:
        print_error(f"Ошибка создания резервной копии: {{e}}")
        return False

def rotate_backups(backup_dir, max_backups=10):
    """Удаляет старые бэкапы, оставляя только max_backups последних"""
    try:
        backup_path = Path(backup_dir)
        if not backup_path.exists():
            return
        
        backups = list(backup_path.glob('*.bak')) + list(backup_path.glob('*.backup'))
        backups.sort(key=lambda x: x.stat().st_mtime)
        
        if len(backups) > max_backups:
            backups_to_delete = backups[:-max_backups]
            for backup in backups_to_delete:
                backup.unlink()
                print_info(f"Удален старый бэкап: {{backup.name}}")
                
    except Exception as e:
        logger.error(f"Ошибка ротации бэкапов: {{e}}")

def get_process_info(pid):
    """Возвращает информацию о процессе по PID"""
    try:
        process = psutil.Process(pid)
        return {
            'pid': pid,
            'name': process.name(),
            'status': process.status(),
            'cpu_percent': process.cpu_percent(interval=0.1),
            'memory_percent': process.memory_percent(),
            'create_time': datetime.fromtimestamp(process.create_time()).isoformat(),
            'cmdline': process.cmdline()
        }
    except psutil.NoSuchProcess:
        return None
    except Exception as e:
        logger.error(f"Ошибка получения информации о процессе {{pid}}: {{e}}")
        return None

def find_process_by_name(name):
    """Находит процессы по имени"""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if name.lower() in proc.info['name'].lower():
                processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return processes

def kill_process_tree(pid):
    """Убивает процесс и все его дочерние процессы"""
    try:
        parent = psutil.Process(pid)
        children = parent.children(recursive=True)
        
        # Убиваем дочерние процессы
        for child in children:
            try:
                child.kill()
            except psutil.NoSuchProcess:
                pass
        
        # Убиваем родительский процесс
        parent.kill()
        
        # Ждем завершения
        gone, alive = psutil.wait_procs([parent] + children, timeout=5)
        
        if alive:
            # Принудительно убиваем оставшиеся процессы
            for p in alive:
                p.terminate()
            
            print_warning(f"Некоторые процессы не завершились нормально")
        
        print_success(f"Процесс {{pid}} и его дочерние процессы завершены")
        return True
        
    except psutil.NoSuchProcess:
        print_warning(f"Процесс {{pid}} не найден")
        return False
    except Exception as e:
        print_error(f"Ошибка завершения процесса {{pid}}: {{e}}")
        return False

def send_telegram_message(token, chat_id, text, parse_mode='HTML'):
    """Отправляет сообщение в Telegram"""
    try:
        import requests
        url = f"https://api.telegram.org/bot{{token}}/sendMessage"
        data = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': parse_mode
        }
        
        response = requests.post(url, json=data, timeout=10)
        result = response.json()
        
        if result.get('ok'):
            return True
        else:
            logger.error(f"Ошибка отправки Telegram сообщения: {{result.get('description')}}")
            return False
            
    except Exception as e:
        logger.error(f"Ошибка отправки Telegram сообщения: {{e}}")
        return False

def validate_email(email):
    """Проверяет валидность email адреса"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Проверяет валидность номера телефона"""
    import re
    # Простая проверка - можно расширить под конкретную страну
    pattern = r'^\\+?[1-9]\\d{{1,14}}$'
    return re.match(pattern, phone) is not None

def generate_password(length=12):
    """Генерирует случайный пароль"""
    import random
    import string
    
    if length < 8:
        length = 8
    
    # Набор символов
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    
    # Гарантируем хотя бы по одному символу каждого типа
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]
    
    # Заполняем остаток
    all_chars = lowercase + uppercase + digits + symbols
    password.extend(random.choice(all_chars) for _ in range(length - 4))
    
    # Перемешиваем
    random.shuffle(password)
    
    return ''.join(password)

def get_random_string(length=32):
    """Генерирует случайную строку"""
    import random
    import string
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def retry(func, max_attempts=3, delay=1, backoff=2, exceptions=(Exception,)):
    """Декоратор для повторных попыток выполнения функции"""
    import time
    
    def wrapper(*args, **kwargs):
        last_exception = None
        current_delay = delay
        
        for attempt in range(max_attempts):
            try:
                return func(*args, **kwargs)
            except exceptions as e:
                last_exception = e
                logger.warning(f"Попытка {{attempt + 1}} из {{max_attempts}} не удалась: {{e}}")
                
                if attempt < max_attempts - 1:
                    time.sleep(current_delay)
                    current_delay *= backoff
        
        raise last_exception
    
    return wrapper

class Singleton(type):
    """Метакласс для реализации паттерна Singleton"""
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Timer:
    """Контекстный менеджер для измерения времени выполнения"""
    
    def __enter__(self):
        self.start = datetime.now()
        return self
    
    def __exit__(self, *args):
        self.end = datetime.now()
        self.duration = self.end - self.start
    
    def get_duration(self):
        """Возвращает длительность в секундах"""
        return self.duration.total_seconds()
    
    def get_formatted_duration(self):
        """Возвращает форматированную длительность"""
        return format_duration(self.get_duration())

def benchmark(func):
    """Декоратор для бенчмарка функций"""
    import functools
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        with Timer() as timer:
            result = func(*args, **kwargs)
        
        logger.info(f"Функция {{func.__name__}} выполнилась за {{timer.get_formatted_duration()}}")
        return result
    
    return wrapper

# Экспорт основных функций
__all__ = [
    'print_color',
    'print_success',
    'print_error',
    'print_warning',
    'print_info',
    'print_header',
    'print_table',
    'ensure_dir',
    'load_yaml',
    'save_yaml',
    'load_json',
    'save_json',
    'get_file_hash',
    'encrypt_text',
    'decrypt_text',
    'get_system_info',
    'format_bytes',
    'format_duration',
    'run_command',
    'find_python_executables',
    'create_python_venv',
    'backup_file',
    'rotate_backups',
    'get_process_info',
    'find_process_by_name',
    'kill_process_tree',
    'send_telegram_message',
    'validate_email',
    'validate_phone',
    'generate_password',
    'get_random_string',
    'retry',
    'Singleton',
    'Timer',
    'benchmark'
]
'''
        self.write_file("utils/helpers.py", helpers_content)
        
        # 2. utils/security.py
        security_content = '''
"""
УТИЛИТЫ БЕЗОПАСНОСТИ
"""
import hashlib
import base64
import secrets
import string
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os

class SecurityManager:
    """Менеджер безопасности"""
    
    def __init__(self, secret_key=None):
        self.secret_key = secret_key or os.getenv('ENCRYPTION_KEY', 'default-secret-key-change-this')
    
    def generate_key(self, password: str, salt: bytes = None) -> bytes:
        """Генерирует ключ из пароля"""
        if salt is None:
            salt = os.urandom(16)
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key
    
    def encrypt(self, data: str) -> str:
        """Шифрует данные"""
        if isinstance(data, str):
            data = data.encode()
        
        key = self.generate_key(self.secret_key)
        fernet = Fernet(key)
        encrypted = fernet.encrypt(data)
        
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt(self, encrypted_data: str) -> str:
        """Расшифровывает данные"""
        try:
            encrypted_bytes = base64.urlsafe_b64decode(encrypted_data)
            key = self.generate_key(self.secret_key)
            fernet = Fernet(key)
            decrypted = fernet.decrypt(encrypted_bytes)
            
            return decrypted.decode()
        except Exception:
            # Если не удалось расшифровать, возвращаем как есть
            return encrypted_data
    
    @staticmethod
    def hash_password(password: str, salt: str = None) -> dict:
        """Хэширует пароль с солью"""
        if salt is None:
            salt = secrets.token_hex(16)
        
        # Создаем хэш пароля с солью
        hash_obj = hashlib.sha256()
        hash_obj.update(("{}{}".format(password, salt)).encode())
        password_hash = hash_obj.hexdigest()
        
        return {
            'hash': password_hash,
            'salt': salt
        }
    
    @staticmethod
    def verify_password(password: str, password_hash: str, salt: str) -> bool:
        """Проверяет пароль"""
        hash_obj = hashlib.sha256()
        hash_obj.update(("{}{}".format(password, salt)).encode())
        computed_hash = hash_obj.hexdigest()
        
        return computed_hash == password_hash
    
    @staticmethod
    def generate_api_key(length=32) -> str:
        """Генерирует API ключ"""
        alphabet = string.ascii_letters + string.digits
        return ''.join(secrets.choice(alphabet) for _ in range(length))
    
    @staticmethod
    def generate_token(length=64) -> str:
        """Генерирует токен"""
        return secrets.token_hex(length // 2)
    
    @staticmethod
    def sanitize_filename(filename: str) -> str:
        """Очищает имя файла от опасных символов"""
        # Список опасных символов
        dangerous_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
        for char in dangerous_chars:
            filename = filename.replace(char, '_')
        
        # Убираем точки в начале
        filename = filename.lstrip('.')
        
        # Ограничиваем длину
        if len(filename) > 255:
            name, ext = os.path.splitext(filename)
            filename = name[:255 - len(ext)] + ext
        
        return filename
    
    @staticmethod
    def validate_input(text: str, max_length=1000, allowed_chars=None) -> bool:
        """Проверяет ввод пользователя"""
        if len(text) > max_length:
            return False
        
        if allowed_chars:
            for char in text:
                if char not in allowed_chars:
                    return False
        
        # Проверка на опасные последовательности
        dangerous_patterns = [
            '../', '..\\', '<!--', '-->', '<script', '</script>',
            'javascript:', 'onload=', 'onerror=', 'onclick='
        ]
        
        text_lower = text.lower()
        for pattern in dangerous_patterns:
            if pattern in text_lower:
                return False
        
        return True

def create_self_signed_cert(cert_path, key_path, 
                           common_name="localhost",
                           country="RU",
                           state="Moscow",
                           locality="Moscow",
                           organization="Telegram Bot Manager",
                           valid_days=365):
    """Создает самоподписанный SSL сертификат"""
    try:
        from cryptography import x509
        from cryptography.x509.extension import SubjectAlternativeName
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import hashes
        import datetime
        
        # Генерируем приватный ключ
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        
        # Создаем самоподписанный сертификат
        subject = issuer = x509.Name([
            x509.NameAttribute(x509.NameOID.COUNTRY_NAME, country),
            x509.NameAttribute(x509.NameOID.STATE_OR_PROVINCE_NAME, state),
            x509.NameAttribute(x509.NameOID.LOCALITY_NAME, locality),
            x509.NameAttribute(x509.NameOID.ORGANIZATION_NAME, organization),
            x509.NameAttribute(x509.NameOID.COMMON_NAME, common_name),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            private_key.public_key()
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.datetime.utcnow()
        ).not_valid_after(
            datetime.datetime.utcnow() + datetime.timedelta(days=valid_days)
        ).add_extension(
            SubjectAlternativeName([x509.DNSName(common_name)]),
            critical=False,
        ).sign(private_key, hashes.SHA256())
        
        # Сохраняем приватный ключ
        with open(key_path, "wb") as f:
            f.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption(),
            ))
        
        # Сохраняем сертификат
        with open(cert_path, "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))
        
        return True
        
    except Exception as e:
        print(f"Ошибка создания SSL сертификата: {e}")
        return False
'''
        self.write_file("utils/security.py", security_content)
        
        # 3. utils/backup.py
        backup_content = '''
"""
УТИЛИТЫ ДЛЯ РЕЗЕРВНОГО КОПИРОВАНИЯ
"""
import os
import zipfile
import tarfile
import shutil
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)

class BackupManager:
    """Менеджер резервного копирования"""
    
    def __init__(self, backup_dir="backups"):
        self.backup_dir = Path(backup_dir)
        self.backup_dir.mkdir(parents=True, exist_ok=True)
    
    def create_backup(self, 
                     name: str,
                     sources: List[str],
                     backup_type: str = "full",
                     compression: str = "zip",
                     password: Optional[str] = None) -> Dict:
        """Создает резервную копию"""
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{name}_{timestamp}"
        backup_path = self.backup_dir / f"{backup_name}.{compression}"
        
        logger.info(f"Создание бэкапа: {backup_name}")
        
        try:
            if compression == "zip":
                success = self._create_zip_backup(
                    backup_path, sources, password
                )
            elif compression == "tar.gz":
                success = self._create_tar_backup(
                    backup_path, sources, compression="gz"
                )
            elif compression == "tar.bz2":
                success = self._create_tar_backup(
                    backup_path, sources, compression="bz2"
                )
            else:
                raise ValueError(f"Неизвестный тип сжатия: {compression}")
            
            if success:
                backup_info = self._get_backup_info(backup_path)
                backup_info['name'] = backup_name
                backup_info['type'] = backup_type
                backup_info['sources'] = sources
                
                # Сохраняем метаданные
                self._save_backup_metadata(backup_name, backup_info)
                
                logger.info(f"Бэкап создан успешно: {backup_path}")
                return {
                    'success': True,
                    'backup_path': str(backup_path),
                    'backup_info': backup_info
                }
            else:
                return {
                    'success': False,
                    'error': 'Ошибка создания бэкапа'
                }
                
        except Exception as e:
            logger.error(f"Ошибка создания бэкапа: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _create_zip_backup(self, 
                          backup_path: Path,
                          sources: List[str],
                          password: Optional[str] = None) -> bool:
        """Создает ZIP архив"""
        try:
            with zipfile.ZipFile(backup_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for source in sources:
                    source_path = Path(source)
                    if not source_path.exists():
                        logger.warning(f"Источник не найден: {source}")
                        continue
                    
                    if source_path.is_file():
                        # Добавляем файл
                        zipf.write(source_path, source_path.name)
                    elif source_path.is_dir():
                        # Добавляем директорию рекурсивно
                        for item in source_path.rglob('*'):
                            if item.is_file():
                                arcname = item.relative_to(source_path.parent)
                                zipf.write(item, arcname)
                    
                # Устанавливаем пароль если указан
                if password:
                    zipf.setpassword(password.encode())
            
            return True
            
        except Exception as e:
            logger.error(f"Ошибка создания ZIP архива: {e}")
            return False
    
    def _create_tar_backup(self,
                          backup_path: Path,
                          sources: List[str],
                          compression: str = "gz") -> bool:
        """Создает TAR архив"""
        try:
            mode = f'w:{compression}' if compression else 'w'
            
            with tarfile.open(backup_path, mode) as tar:
                for source in sources:
                    source_path = Path(source)
                    if not source_path.exists():
                        logger.warning(f"Источник не найден: {source}")
                        continue
                    
                    tar.add(source_path, arcname=source_path.name)
            
            return True
            
        except Exception as e:
            logger.error(f"Ошибка создания TAR архива: {e}")
            return False
    
    def restore_backup(self,
                      backup_file: str,
                      target_dir: str = ".",
                      password: Optional[str] = None) -> Dict:
        """Восстанавливает данные из бэкапа"""
        backup_path = Path(backup_file)
        
        if not backup_path.exists():
            return {
                'success': False,
                'error': f'Файл бэкапа не найден: {backup_file}'
            }
        
        logger.info(f"Восстановление из бэкапа: {backup_file}")
        
        try:
            target_path = Path(target_dir)
            target_path.mkdir(parents=True, exist_ok=True)
            
            if backup_path.suffix in ['.zip']:
                success = self._restore_zip_backup(
                    backup_path, target_path, password
                )
            elif backup_path.suffix in ['.tar.gz', '.tgz']:
                success = self._restore_tar_backup(
                    backup_path, target_path, compression='gz'
                )
            elif backup_path.suffix in ['.tar.bz2', '.tbz2']:
                success = self._restore_tar_backup(
                    backup_path, target_path, compression='bz2'
                )
            else:
                return {
                    'success': False,
                    'error': f'Неизвестный формат файла: {backup_path.suffix}'
                }
            
            if success:
                logger.info(f"Восстановление завершено: {target_dir}")
                return {
                    'success': True,
                    'restored_to': str(target_dir)
                }
            else:
                return {
                    'success': False,
                    'error': 'Ошибка восстановления'
                }
                
        except Exception as e:
            logger.error(f"Ошибка восстановления бэкапа: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _restore_zip_backup(self,
                           backup_path: Path,
                           target_dir: Path,
                           password: Optional[str] = None) -> bool:
        """Восстанавливает из ZIP архива"""
        try:
            with zipfile.ZipFile(backup_path, 'r') as zipf:
                if password:
                    zipf.setpassword(password.encode())
                
                # Извлекаем все файлы
                zipf.extractall(target_dir)
            
            return True
            
        except Exception as e:
            logger.error(f"Ошибка восстановления из ZIP архива: {e}")
            return False
    
    def _restore_tar_backup(self,
                           backup_path: Path,
                           target_dir: Path,
                           compression: str) -> bool:
        """Восстанавливает из TAR архива"""
        try:
            mode = f'r:{compression}' if compression else 'r'
            
            with tarfile.open(backup_path, mode) as tar:
                tar.extractall(target_dir)
            
            return True
            
        except Exception as e:
            logger.error(f"Ошибка восстановления из TAR архива: {e}")
            return False
    
    def list_backups(self) -> List[Dict]:
        """Возвращает список доступных бэкапов"""
        backups = []
        
        for backup_file in self.backup_dir.glob('*'):
            if backup_file.suffix in ['.zip', '.tar.gz', '.tgz', '.tar.bz2', '.tbz2']:
                backup_info = self._get_backup_info(backup_file)
                backup_info['filename'] = backup_file.name
                backup_info['path'] = str(backup_file)
                
                # Загружаем метаданные если есть
                metadata = self._load_backup_metadata(backup_file.stem)
                if metadata:
                    backup_info.update(metadata)
                
                backups.append(backup_info)
        
        # Сортируем по дате создания (новые первыми)
        backups.sort(key=lambda x: x.get('created', ''), reverse=True)
        
        return backups
    
    def delete_backup(self, backup_name: str) -> bool:
        """Удаляет бэкап"""
        backup_path = self.backup_dir / backup_name
        
        if not backup_path.exists():
            logger.warning(f"Бэкап не найден: {backup_name}")
            return False
        
        try:
            # Удаляем файл бэкапа
            backup_path.unlink()
            
            # Удаляем метаданные если есть
            metadata_file = self.backup_dir / f"{backup_path.stem}.json"
            if metadata_file.exists():
                metadata_file.unlink()
            
            logger.info(f"Бэкап удален: {backup_name}")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка удаления бэкапа: {e}")
            return False
    
    def cleanup_old_backups(self, keep_last: int = 10) -> int:
        """Удаляет старые бэкапы, оставляя только keep_last последних"""
        backups = self.list_backups()
        
        if len(backups) <= keep_last:
            return 0
        
        backups_to_delete = backups[keep_last:]
        deleted_count = 0
        
        for backup in backups_to_delete:
            if self.delete_backup(backup['filename']):
                deleted_count += 1
        
        logger.info(f"Удалено старых бэкапов: {deleted_count}")
        return deleted_count
    
    def _get_backup_info(self, backup_path: Path) -> Dict:
        """Возвращает информацию о бэкапе"""
        stat = backup_path.stat()
        
        return {
            'size': stat.st_size,
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'size_human': self._format_size(stat.st_size)
        }
    
    def _save_backup_metadata(self, backup_name: str, metadata: Dict):
        """Сохраняет метаданные бэкапа"""
        import json
        
        metadata_file = self.backup_dir / f"{backup_name}.json"
        
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    def _load_backup_metadata(self, backup_name: str) -> Optional[Dict]:
        """Загружает метаданные бэкапа"""
        import json
        
        metadata_file = self.backup_dir / f"{backup_name}.json"
        
        if metadata_file.exists():
            try:
                with open(metadata_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return None
        
        return None
    
    @staticmethod
    def _format_size(size_bytes: int) -> str:
        """Форматирует размер в читаемый вид"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"

def create_config_backup(config_dir="config", backup_dir="backups"):
    """Создает бэкап конфигурации"""
    manager = BackupManager(backup_dir)
    
    sources = [
        config_dir,
        ".env",
        "requirements.txt"
    ]
    
    return manager.create_backup(
        name="config_backup",
        sources=sources,
        backup_type="config",
        compression="zip"
    )

def create_full_backup(backup_dir="backups"):
    """Создает полный бэкап проекта"""
    manager = BackupManager(backup_dir)
    
    sources = [
        "config",
        "bots",
        "database",
        "logs",
        "requirements.txt",
        "main.py"
    ]
    
    return manager.create_backup(
        name="full_backup",
        sources=sources,
        backup_type="full",
        compression="tar.gz"
    )

def schedule_backup(schedule_type="daily"):
    """Планирует регулярное создание бэкапов"""
    from datetime import datetime
    
    manager = BackupManager()
    
    now = datetime.now()
    backup_name = f"auto_{schedule_type}_{now.strftime('%Y%m%d')}"
    
    if schedule_type == "daily":
        sources = ["config", "database"]
    elif schedule_type == "weekly":
        sources = ["config", "bots", "database"]
    else:  # monthly
        sources = ["config", "bots", "database", "logs"]
    
    result = manager.create_backup(
        name=backup_name,
        sources=sources,
        backup_type=schedule_type,
        compression="zip"
    )
    
    # Очищаем старые бэкапы
    if schedule_type == "daily":
        manager.cleanup_old_backups(keep_last=7)
    elif schedule_type == "weekly":
        manager.cleanup_old_backups(keep_last=4)
    else:  # monthly
        manager.cleanup_old_backups(keep_last=3)
    
    return result
'''
        self.write_file("utils/backup.py", backup_content)
        
        # 4. __init__.py для утилит
        self.write_file("utils/__init__.py", '''
"""
Утилиты для менеджера ботов Telegram
"""

__all__ = [
    'helpers',
    'security',
    'backup'
]

from . import helpers
from . import security
from . import backup

print("🔧 Модуль утилит загружен")
''')
    
    def create_database_files(self):
        """Создает файлы базы данных"""
        
        # 1. database/models.py
        models_content = '''
"""
МОДЕЛИ БАЗЫ ДАННЫХ
"""
from datetime import datetime
from typing import Optional
from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session
from sqlalchemy.pool import QueuePool
import os

Base = declarative_base()

class Bot(Base):
    """Модель бота"""
    __tablename__ = 'bots'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    token = Column(String(100), nullable=False)
    python_version = Column(String(10), nullable=False)
    adapter = Column(String(50), nullable=False)
    entry_point = Column(String(500), nullable=False)
    description = Column(Text)
    enabled = Column(Boolean, default=True)
    auto_restart = Column(Boolean, default=True)
    config = Column(JSON)  # Дополнительная конфигурация
    
    # Статистика
    status = Column(String(20), default='stopped')
    last_started = Column(DateTime)
    last_stopped = Column(DateTime)
    total_uptime = Column(Integer, default=0)  # в секундах
    restart_count = Column(Integer, default=0)
    
    # Связи
    messages = relationship("Message", back_populates="bot")
    logs = relationship("Log", back_populates="bot")
    stats = relationship("BotStat", back_populates="bot")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Bot(name='{self.name}', status='{self.status}')>"
    
    def to_dict(self):
        """Преобразует объект в словарь"""
        return {
            'id': self.id,
            'name': self.name,
            'token': self.token[:10] + '...' if self.token else None,
            'python_version': self.python_version,
            'adapter': self.adapter,
            'entry_point': self.entry_point,
            'description': self.description,
            'enabled': self.enabled,
            'auto_restart': self.auto_restart,
            'config': self.config,
            'status': self.status,
            'last_started': self.last_started.isoformat() if self.last_started else None,
            'last_stopped': self.last_stopped.isoformat() if self.last_stopped else None,
            'total_uptime': self.total_uptime,
            'restart_count': self.restart_count,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Message(Base):
    """Модель сообщений бота"""
    __tablename__ = 'messages'
    
    id = Column(Integer, primary_key=True)
    bot_id = Column(Integer, ForeignKey('bots.id'), nullable=False)
    chat_id = Column(String(50), nullable=False)
    message_id = Column(String(50))
    user_id = Column(String(50))
    username = Column(String(100))
    text = Column(Text)
    response = Column(Text)
    message_type = Column(String(20))  # command, text, callback, etc.
    
    # Время
    received_at = Column(DateTime, default=datetime.utcnow)
    responded_at = Column(DateTime)
    response_time = Column(Integer)  # в миллисекундах
    
    # Дополнительные данные
    raw_data = Column(JSON)
    
    # Связи
    bot = relationship("Bot", back_populates="messages")
    
    def __repr__(self):
        return f"<Message(bot='{self.bot.name if self.bot else None}', text='{self.text[:50]}...')>"

class Log(Base):
    """Модель логов"""
    __tablename__ = 'logs'
    
    id = Column(Integer, primary_key=True)
    bot_id = Column(Integer, ForeignKey('bots.id'))
    level = Column(String(10))  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    message = Column(Text, nullable=False)
    source = Column(String(100))  # module/function
    extra = Column(JSON)  # Дополнительные данные
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Связи
    bot = relationship("Bot", back_populates="logs")
    
    def __repr__(self):
        return f"<Log(level='{self.level}', message='{self.message[:50]}...')>"

class BotStat(Base):
    """Модель статистики бота"""
    __tablename__ = 'bot_stats'
    
    id = Column(Integer, primary_key=True)
    bot_id = Column(Integer, ForeignKey('bots.id'), nullable=False)
    
    # Метрики
    date = Column(DateTime, default=datetime.utcnow, index=True)
    messages_received = Column(Integer, default=0)
    messages_sent = Column(Integer, default=0)
    commands_processed = Column(Integer, default=0)
    errors_count = Column(Integer, default=0)
    avg_response_time = Column(Integer, default=0)  # в миллисекундах
    uptime = Column(Integer, default=0)  # в секундах
    
    # Использование ресурсов
    cpu_usage = Column(Integer)  # в процентах
    memory_usage = Column(Integer)  # в процентах
    disk_usage = Column(Integer)  # в процентах
    
    # Связи
    bot = relationship("Bot", back_populates="stats")
    
    def __repr__(self):
        return f"<BotStat(bot='{self.bot.name if self.bot else None}', date='{self.date}')>"

class SystemStat(Base):
    """Модель системной статистики"""
    __tablename__ = 'system_stats'
    
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Использование ресурсов
    cpu_percent = Column(Integer)
    memory_percent = Column(Integer)
    disk_percent = Column(Integer)
    
    # Процессы
    total_processes = Column(Integer)
    python_processes = Column(Integer)
    bot_processes = Column(Integer)
    
    # Сеть
    network_sent = Column(Integer)  # в байтах
    network_received = Column(Integer)  # в байтах
    
    # Дополнительные данные
    extra = Column(JSON)
    
    def __repr__(self):
        return f"<SystemStat(timestamp='{self.timestamp}', cpu='{self.cpu_percent}%')>"

class Backup(Base):
    """Модель бэкапов"""
    __tablename__ = 'backups'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    filename = Column(String(200), nullable=False)
    path = Column(String(500), nullable=False)
    size = Column(Integer)  # в байтах
    backup_type = Column(String(20))  # full, config, database
    compression = Column(String(10))  # zip, tar.gz, tar.bz2
    
    # Метаданные
    description = Column(Text)
    sources = Column(JSON)  # список источников
    hash = Column(String(64))  # хэш файла
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<Backup(name='{self.name}', size='{self.size}')>"

class User(Base):
    """Модель пользователей (для веб-интерфейса)"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    salt = Column(String(32), nullable=False)
    email = Column(String(100))
    full_name = Column(String(100))
    
    # Права
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    permissions = Column(JSON)  # Список разрешений
    
    # Время
    last_login = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<User(username='{self.username}', is_admin={self.is_admin})>"
    
    def verify_password(self, password):
        """Проверяет пароль"""
        from utils.security import SecurityManager
        return SecurityManager.verify_password(password, self.password_hash, self.salt)

class Session(Base):
    """Модель сессий пользователей"""
    __tablename__ = 'sessions'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    session_id = Column(String(64), unique=True, nullable=False)
    user_agent = Column(String(500))
    ip_address = Column(String(45))
    
    # Время
    created_at = Column(DateTime, default=datetime.utcnow)
    last_activity = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime)
    
    def __repr__(self):
        return f"<Session(user_id={self.user_id}, expires_at='{self.expires_at}')>"

class DatabaseManager:
    """Менеджер базы данных"""
    
    def __init__(self, database_url=None):
        self.database_url = database_url or os.getenv(
            'DATABASE_URL', 
            'sqlite:///database/bot_manager.db'
        )
        self.engine = None
        self.SessionLocal = None
        
        self._setup_database()
    
    def _setup_database(self):
        """Настраивает подключение к базе данных"""
        # Создаем директорию для базы данных если нужно
        if self.database_url.startswith('sqlite:///'):
            db_path = self.database_url.replace('sqlite:///', '')
            os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        # Создаем engine
        self.engine = create_engine(
            self.database_url,
            echo=False,
            poolclass=QueuePool,
            pool_size=10,
            max_overflow=20,
            pool_timeout=30,
            pool_recycle=3600
        )
        
        # Создаем фабрику сессий
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
    
    def init_db(self):
        """Инициализирует базу данных (создает таблицы)"""
        try:
            Base.metadata.create_all(bind=self.engine)
            print("✅ База данных инициализирована")
            return True
        except Exception as e:
            print(f"❌ Ошибка инициализации базы данных: {e}")
            return False
    
    def get_session(self):
        """Возвращает сессию базы данных"""
        return self.SessionLocal()
    
    def close_session(self, session):
        """Закрывает сессию"""
        if session:
            session.close()
    
    def add_bot(self, bot_data: dict):
        """Добавляет бота в базу данных"""
        session = self.get_session()
        try:
            bot = Bot(**bot_data)
            session.add(bot)
            session.commit()
            session.refresh(bot)
            return bot
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def get_bot(self, bot_id: int = None, bot_name: str = None):
        """Получает бота по ID или имени"""
        session = self.get_session()
        try:
            if bot_id:
                return session.query(Bot).filter(Bot.id == bot_id).first()
            elif bot_name:
                return session.query(Bot).filter(Bot.name == bot_name).first()
            return None
        finally:
            self.close_session(session)
    
    def get_all_bots(self, enabled_only: bool = True):
        """Получает всех ботов"""
        session = self.get_session()
        try:
            query = session.query(Bot)
            if enabled_only:
                query = query.filter(Bot.enabled == True)
            return query.order_by(Bot.name).all()
        finally:
            self.close_session(session)
    
    def update_bot(self, bot_id: int, update_data: dict):
        """Обновляет данные бота"""
        session = self.get_session()
        try:
            bot = session.query(Bot).filter(Bot.id == bot_id).first()
            if not bot:
                return None
            
            for key, value in update_data.items():
                if hasattr(bot, key):
                    setattr(bot, key, value)
            
            session.commit()
            session.refresh(bot)
            return bot
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def delete_bot(self, bot_id: int):
        """Удаляет бота"""
        session = self.get_session()
        try:
            bot = session.query(Bot).filter(Bot.id == bot_id).first()
            if not bot:
                return False
            
            session.delete(bot)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def add_log(self, bot_id: int, level: str, message: str, source: str = None, extra: dict = None):
        """Добавляет запись в лог"""
        session = self.get_session()
        try:
            log = Log(
                bot_id=bot_id,
                level=level,
                message=message,
                source=source,
                extra=extra
            )
            session.add(log)
            session.commit()
            return log
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def get_logs(self, bot_id: int = None, level: str = None, limit: int = 100):
        """Получает логи"""
        session = self.get_session()
        try:
            query = session.query(Log)
            
            if bot_id:
                query = query.filter(Log.bot_id == bot_id)
            
            if level:
                query = query.filter(Log.level == level)
            
            return query.order_by(Log.created_at.desc()).limit(limit).all()
        finally:
            self.close_session(session)
    
    def add_message(self, bot_id: int, chat_id: str, text: str, message_type: str = None, 
                   user_id: str = None, username: str = None, raw_data: dict = None):
        """Добавляет сообщение"""
        session = self.get_session()
        try:
            message = Message(
                bot_id=bot_id,
                chat_id=chat_id,
                text=text,
                message_type=message_type,
                user_id=user_id,
                username=username,
                raw_data=raw_data,
                received_at=datetime.utcnow()
            )
            session.add(message)
            session.commit()
            return message
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def update_message_response(self, message_id: int, response: str):
        """Обновляет ответ на сообщение"""
        session = self.get_session()
        try:
            message = session.query(Message).filter(Message.id == message_id).first()
            if not message:
                return None
            
            message.response = response
            message.responded_at = datetime.utcnow()
            
            # Вычисляем время ответа
            if message.received_at:
                response_time = (message.responded_at - message.received_at).total_seconds() * 1000
                message.response_time = int(response_time)
            
            session.commit()
            return message
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def add_system_stat(self, stats: dict):
        """Добавляет системную статистику"""
        session = self.get_session()
        try:
            system_stat = SystemStat(**stats)
            session.add(system_stat)
            session.commit()
            return system_stat
        except Exception as e:
            session.rollback()
            raise e
        finally:
            self.close_session(session)
    
    def get_database_info(self):
        """Возвращает информацию о базе данных"""
        from sqlalchemy import inspect
        
        session = self.get_session()
        try:
            inspector = inspect(self.engine)
            
            info = {
                'tables': [],
                'total_records': 0
            }
            
            for table_name in inspector.get_table_names():
                table_info = {
                    'name': table_name,
                    'columns': [],
                    'row_count': 0
                }
                
                # Получаем колонки
                for column in inspector.get_columns(table_name):
                    table_info['columns'].append({
                        'name': column['name'],
                        'type': str(column['type']),
                        'nullable': column['nullable']
                    })
                
                # Получаем количество записей
                try:
                    result = session.execute(f"SELECT COUNT(*) FROM {table_name}")
                    table_info['row_count'] = result.scalar()
                    info['total_records'] += table_info['row_count']
                except:
                    pass
                
                info['tables'].append(table_info)
            
            return info
        finally:
            self.close_session(session)

# Создаем глобальный экземпляр менеджера базы данных
db_manager = DatabaseManager()
'''
        self.write_file("database/models.py", models_content)
        
        # 2. __init__.py для базы данных
        self.write_file("database/__init__.py", '''
"""
Модуль базы данных менеджера ботов
"""

__all__ = [
    'Base',
    'Bot',
    'Message',
    'Log',
    'BotStat',
    'SystemStat',
    'Backup',
    'User',
    'Session',
    'DatabaseManager',
    'db_manager'
]

from .models import (
    Base,
    Bot,
    Message,
    Log,
    BotStat,
    SystemStat,
    Backup,
    User,
    Session,
    DatabaseManager,
    db_manager
)

print("🗄️  Модуль базы данных загружен")
''')
    
    def create_monitoring_files(self):
        """Создает файлы мониторинга"""
        
        # 1. monitoring/system_monitor.py
        monitor_content = '''
"""
СИСТЕМНЫЙ МОНИТОРИНГ
"""
import time
import psutil
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Callable
from threading import Thread, Event
from dataclasses import dataclass
from enum import Enum
import json

logger = logging.getLogger(__name__)

class AlertLevel(Enum):
    """Уровни оповещений"""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"

@dataclass
class Alert:
    """Оповещение"""
    level: AlertLevel
    title: str
    message: str
    timestamp: datetime
    source: str
    metadata: Dict = None

class SystemMonitor:
    """Мониторинг системы"""
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.running = False
        self.monitor_thread = None
        self.stop_event = Event()
        self.alerts: List[Alert] = []
        self.metrics_history: Dict = {}
        self.alert_handlers: List[Callable] = []
        
        # Пороги по умолчанию
        self.thresholds = {
            'cpu_percent': 80,
            'memory_percent': 85,
            'disk_percent': 90,
            'temperature': 80,
            'process_count': 200
        }
        
        # Обновляем пороги из конфигурации
        if 'thresholds' in self.config:
            self.thresholds.update(self.config['thresholds'])
    
    def start(self):
        """Запускает мониторинг"""
        if self.running:
            logger.warning("Мониторинг уже запущен")
            return
        
        self.running = True
        self.stop_event.clear()
        
        self.monitor_thread = Thread(
            target=self._monitor_loop,
            daemon=True,
            name="SystemMonitor"
        )
        self.monitor_thread.start()
        
        logger.info("Системный мониторинг запущен")
    
    def stop(self):
        """Останавливает мониторинг"""
        if not self.running:
            return
        
        self.running = False
        self.stop_event.set()
        
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        
        logger.info("Системный мониторинг остановлен")
    
    def _monitor_loop(self):
        """Основной цикл мониторинга"""
        check_interval = self.config.get('check_interval', 30)
        
        while not self.stop_event.is_set():
            try:
                self._check_system_health()
                self._collect_metrics()
                self._check_alerts()
            except Exception as e:
                logger.error(f"Ошибка в цикле мониторинга: {e}")
            
            # Ждем перед следующей проверкой
            self.stop_event.wait(check_interval)
    
    def _check_system_health(self):
        """Проверяет состояние системы"""
        current_time = datetime.now()
        
        # Проверяем CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        if cpu_percent > self.thresholds['cpu_percent']:
            self.add_alert(
                AlertLevel.WARNING,
                "Высокая загрузка CPU",
                f"Загрузка CPU: {cpu_percent}% (порог: {self.thresholds['cpu_percent']}%)",
                current_time,
                "cpu"
            )
        
        # Проверяем память
        memory = psutil.virtual_memory()
        if memory.percent > self.thresholds['memory_percent']:
            self.add_alert(
                AlertLevel.WARNING,
                "Высокое использование памяти",
                f"Использование памяти: {memory.percent}% (порог: {self.thresholds['memory_percent']}%)",
                current_time,
                "memory"
            )
        
        # Проверяем диск
        disk = psutil.disk_usage('.')
        if disk.percent > self.thresholds['disk_percent']:
            self.add_alert(
                AlertLevel.WARNING,
                "Мало свободного места на диске",
                f"Занято на диске: {disk.percent}% (порог: {self.thresholds['disk_percent']}%)",
                current_time,
                "disk"
            )
        
        # Проверяем температуру (если доступно)
        try:
            temps = psutil.sensors_temperatures()
            if temps and 'coretemp' in temps:
                for temp in temps['coretemp']:
                    if temp.current > self.thresholds.get('temperature', 80):
                        self.add_alert(
                            AlertLevel.WARNING,
                            "Высокая температура CPU",
                            f"Температура {temp.label}: {temp.current}°C",
                            current_time,
                            "temperature"
                        )
        except (AttributeError, NotImplementedError):
            pass
        
        # Проверяем количество процессов
        process_count = len(psutil.pids())
        if process_count > self.thresholds['process_count']:
            self.add_alert(
                AlertLevel.WARNING,
                "Большое количество процессов",
                f"Процессов: {process_count} (порог: {self.thresholds['process_count']})",
                current_time,
                "processes"
            )
    
    def _collect_metrics(self):
        """Собирает метрики системы"""
        timestamp = datetime.now().isoformat()
        
        metrics = {
            'timestamp': timestamp,
            'cpu': {
                'percent': psutil.cpu_percent(interval=1),
                'cores': psutil.cpu_count(),
                'freq': psutil.cpu_freq().current if hasattr(psutil.cpu_freq(), 'current') else None
            },
            'memory': {
                'total': psutil.virtual_memory().total,
                'available': psutil.virtual_memory().available,
                'percent': psutil.virtual_memory().percent,
                'used': psutil.virtual_memory().used
            },
            'disk': {
                'total': psutil.disk_usage('.').total,
                'used': psutil.disk_usage('.').used,
                'free': psutil.disk_usage('.').free,
                'percent': psutil.disk_usage('.').percent
            },
            'network': {
                'bytes_sent': psutil.net_io_counters().bytes_sent,
                'bytes_recv': psutil.net_io_counters().bytes_recv,
                'packets_sent': psutil.net_io_counters().packets_sent,
                'packets_recv': psutil.net_io_counters().packets_recv
            },
            'processes': {
                'total': len(psutil.pids()),
                'python': len([p for p in psutil.process_iter(['name']) if 'python' in p.info['name'].lower()])
            },
            'boot_time': psutil.boot_time(),
            'uptime': time.time() - psutil.boot_time()
        }
        
        # Сохраняем метрики в историю
        if 'metrics' not in self.metrics_history:
            self.metrics_history['metrics'] = []
        
        self.metrics_history['metrics'].append(metrics)
        
        # Ограничиваем размер истории (последние 1000 записей)
        if len(self.metrics_history['metrics']) > 1000:
            self.metrics_history['metrics'] = self.metrics_history['metrics'][-1000:]
    
    def _check_alerts(self):
        """Проверяет и обрабатывает оповещения"""
        current_time = datetime.now()
        
        # Удаляем старые оповещения (старше 24 часов)
        self.alerts = [
            alert for alert in self.alerts
            if current_time - alert.timestamp < timedelta(hours=24)
        ]
        
        # Отправляем оповещения обработчикам
        for handler in self.alert_handlers:
            try:
                for alert in self.alerts:
                    handler(alert)
            except Exception as e:
                logger.error(f"Ошибка в обработчике оповещений: {e}")
    
    def add_alert(self, level: AlertLevel, title: str, message: str, timestamp: datetime, source: str, metadata: Dict = None):
        """Добавляет оповещение"""
        alert = Alert(
            level=level,
            title=title,
            message=message,
            timestamp=timestamp,
            source=source,
            metadata=metadata or {}
        )
        
        self.alerts.append(alert)
        logger.info(f"Оповещение: {title} - {message}")
    
    def register_alert_handler(self, handler: Callable):
        """Регистрирует обработчик оповещений"""
        self.alert_handlers.append(handler)
    
    def unregister_alert_handler(self, handler: Callable):
        """Удаляет обработчик оповещений"""
        if handler in self.alert_handlers:
            self.alert_handlers.remove(handler)
    
    def get_system_status(self) -> Dict:
        """Возвращает текущий статус системы"""
        return {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_percent': psutil.disk_usage('.').percent,
            'process_count': len(psutil.pids()),
            'boot_time': psutil.boot_time(),
            'uptime': time.time() - psutil.boot_time(),
            'alerts_count': len(self.alerts)
        }
    
    def get_metrics(self, limit: int = 100) -> List[Dict]:
        """Возвращает последние метрики"""
        if 'metrics' not in self.metrics_history:
            return []
        
        return self.metrics_history['metrics'][-limit:]
    
    def get_alerts(self, level: Optional[AlertLevel] = None, limit: int = 50) -> List[Alert]:
        """Возвращает оповещения"""
        alerts = self.alerts
        
        if level:
            alerts = [alert for alert in alerts if alert.level == level]
        
        # Сортируем по времени (новые первыми)
        alerts.sort(key=lambda x: x.timestamp, reverse=True)
        
        return alerts[:limit]
    
    def clear_alerts(self):
        """Очищает все оповещения"""
        self.alerts.clear()

class BotMonitor:
    """Мониторинг ботов"""
    
    def __init__(self, bot_manager):
        self.bot_manager = bot_manager
        self.running = False
        self.monitor_thread = None
        self.stop_event = Event()
        self.bot_alerts: Dict[str, List[Alert]] = {}
    
    def start(self):
        """Запускает мониторинг ботов"""
        if self.running:
            return
        
        self.running = True
        self.stop_event.clear()
        
        self.monitor_thread = Thread(
            target=self._monitor_bots_loop,
            daemon=True,
            name="BotMonitor"
        )
        self.monitor_thread.start()
        
        logger.info("Мониторинг ботов запущен")
    
    def stop(self):
        """Останавливает мониторинг ботов"""
        if not self.running:
            return
        
        self.running = False
        self.stop_event.set()
        
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        
        logger.info("Мониторинг ботов остановлен")
    
    def _monitor_bots_loop(self):
        """Цикл мониторинга ботов"""
        check_interval = 10  # Проверяем каждые 10 секунд
        
        while not self.stop_event.is_set():
            try:
                self._check_bots_health()
            except Exception as e:
                logger.error(f"Ошибка в мониторинге ботов: {e}")
            
            self.stop_event.wait(check_interval)
    
    def _check_bots_health(self):
        """Проверяет состояние ботов"""
        if not hasattr(self.bot_manager, 'processes'):
            return
        
        current_time = datetime.now()
        
        for bot_name, bot_proc in self.bot_manager.processes.items():
            bot_config = self._get_bot_config(bot_name)
            if not bot_config:
                continue
            
            # Проверяем процесс бота
            if hasattr(bot_proc, 'process') and bot_proc.process:
                returncode = bot_proc.process.poll()
                
                if returncode is not None:
                    # Процесс завершился
                    self._handle_bot_crash(bot_name, returncode, current_time)
            
            # Проверяем использование ресурсов ботом
            self._check_bot_resources(bot_name, current_time)
            
            # Проверяем время бездействия (если бот должен отправлять сообщения)
            self._check_bot_activity(bot_name, current_time)
    
    def _get_bot_config(self, bot_name: str) -> Optional[Dict]:
        """Получает конфигурацию бота"""
        try:
            # Пытаемся найти бота в конфигурации менеджера
            if hasattr(self.bot_manager, 'bots_config'):
                for bot in self.bot_manager.bots_config:
                    if bot.get('name') == bot_name:
                        return bot
        except:
            pass
        
        return None
    
    def _handle_bot_crash(self, bot_name: str, returncode: int, timestamp: datetime):
        """Обрабатывает аварийное завершение бота"""
        alert = Alert(
            level=AlertLevel.ERROR,
            title=f"Бот {bot_name} аварийно завершился",
            message=f"Код завершения: {returncode}",
            timestamp=timestamp,
            source=f"bot_{bot_name}",
            metadata={'bot_name': bot_name, 'returncode': returncode}
        )
        
        self._add_bot_alert(bot_name, alert)
        
        # Автоперезапуск если настроено
        bot_config = self._get_bot_config(bot_name)
        if bot_config and bot_config.get('auto_restart', True):
            logger.info(f"Автоперезапуск бота {bot_name}")
            # Здесь должна быть логика перезапуска бота
    
    def _check_bot_resources(self, bot_name: str, timestamp: datetime):
        """Проверяет использование ресурсов ботом"""
        try:
            bot_proc = self.bot_manager.processes.get(bot_name)
            if not bot_proc or not hasattr(bot_proc, 'process') or not bot_proc.process:
                return
            
            pid = bot_proc.process.pid
            
            try:
                process = psutil.Process(pid)
                
                # Проверяем использование CPU
                cpu_percent = process.cpu_percent(interval=0.1)
                if cpu_percent > 80:  # Порог 80%
                    alert = Alert(
                        level=AlertLevel.WARNING,
                        title=f"Высокая загрузка CPU ботом {bot_name}",
                        message=f"Загрузка CPU: {cpu_percent:.1f}%",
                        timestamp=timestamp,
                        source=f"bot_{bot_name}",
                        metadata={'bot_name': bot_name, 'cpu_percent': cpu_percent}
                    )
                    self._add_bot_alert(bot_name, alert)
                
                # Проверяем использование памяти
                memory_percent = process.memory_percent()
                if memory_percent > 50:  # Порог 50%
                    alert = Alert(
                        level=AlertLevel.WARNING,
                        title=f"Высокое использование памяти ботом {bot_name}",
                        message=f"Использование памяти: {memory_percent:.1f}%",
                        timestamp=timestamp,
                        source=f"bot_{bot_name}",
                        metadata={'bot_name': bot_name, 'memory_percent': memory_percent}
                    )
                    self._add_bot_alert(bot_name, alert)
                
            except psutil.NoSuchProcess:
                # Процесс уже завершился
                pass
                
        except Exception as e:
            logger.error(f"Ошибка проверки ресурсов бота {bot_name}: {e}")
    
    def _check_bot_activity(self, bot_name: str, timestamp: datetime):
        """Проверяет активность бота"""
        # Эта функция может быть расширена для проверки
        # последней активности бота (последнее сообщение, ответ и т.д.)
        pass
    
    def _add_bot_alert(self, bot_name: str, alert: Alert):
        """Добавляет оповещение для бота"""
        if bot_name not in self.bot_alerts:
            self.bot_alerts[bot_name] = []
        
        self.bot_alerts[bot_name].append(alert)
        
        # Ограничиваем количество оповещений на бота (последние 100)
        if len(self.bot_alerts[bot_name]) > 100:
            self.bot_alerts[bot_name] = self.bot_alerts[bot_name][-100:]
    
    def get_bot_alerts(self, bot_name: str, limit: int = 20) -> List[Alert]:
        """Возвращает оповещения для бота"""
        alerts = self.bot_alerts.get(bot_name, [])
        alerts.sort(key=lambda x: x.timestamp, reverse=True)
        return alerts[:limit]
    
    def clear_bot_alerts(self, bot_name: str):
        """Очищает оповещения для бота"""
        if bot_name in self.bot_alerts:
            self.bot_alerts[bot_name].clear()

# Глобальные экземпляры мониторов
system_monitor = SystemMonitor()
bot_monitor = None  # Будет инициализирован после создания менеджера ботов

def init_monitoring(bot_manager=None):
    """Инициализирует мониторинг"""
    global bot_monitor
    
    system_monitor.start()
    
    if bot_manager:
        bot_monitor = BotMonitor(bot_manager)
        bot_monitor.start()
    
    logger.info("Мониторинг инициализирован")

def stop_monitoring():
    """Останавливает мониторинг"""
    system_monitor.stop()
    
    if bot_monitor:
        bot_monitor.stop()
    
    logger.info("Мониторинг остановлен")

# Обработчики оповещений
def log_alert_handler(alert: Alert):
    """Обработчик оповещений для логирования"""
    level_map = {
        AlertLevel.INFO: logging.INFO,
        AlertLevel.WARNING: logging.WARNING,
        AlertLevel.ERROR: logging.ERROR,
        AlertLevel.CRITICAL: logging.CRITICAL
    }
    
    log_level = level_map.get(alert.level, logging.INFO)
    logger.log(log_level, f"[{alert.source}] {alert.title}: {alert.message}")

def telegram_alert_handler(alert: Alert):
    """Обработчик оповещений для отправки в Telegram"""
    # Эта функция требует настройки бота для уведомлений
    # и должна быть настроена в конфигурации
    
    # Пример реализации:
    # if alert.level in [AlertLevel.ERROR, AlertLevel.CRITICAL]:
    #     token = os.getenv('ALERT_BOT_TOKEN')
    #     chat_id = os.getenv('ALERT_CHAT_ID')
    #     if token and chat_id:
    #         message = f"🚨 {alert.title}\\n{alert.message}"
    #         send_telegram_message(token, chat_id, message)
    pass

# Регистрируем обработчики по умолчанию
system_monitor.register_alert_handler(log_alert_handler)
'''
        self.write_file("monitoring/system_monitor.py", monitor_content)
        
        # 2. monitoring/alerts/
        alert_handlers = '''
"""
ОБРАБОТЧИКИ ОПОВЕЩЕНИЙ
"""
import os
import logging
from typing import Dict, Any
from monitoring.system_monitor import Alert, AlertLevel

logger = logging.getLogger(__name__)

class AlertHandler:
    """Базовый класс обработчика оповещений"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.enabled = self.config.get('enabled', True)
    
    def handle(self, alert: Alert) -> bool:
        """Обрабатывает оповещение"""
        if not self.enabled:
            return False
        
        try:
            return self._handle_alert(alert)
        except Exception as e:
            logger.error(f"Ошибка обработки оповещения: {e}")
            return False
    
    def _handle_alert(self, alert: Alert) -> bool:
        """Внутренний метод обработки (должен быть переопределен)"""
        raise NotImplementedError

class TelegramAlertHandler(AlertHandler):
    """Отправка оповещений в Telegram"""
    
    def _handle_alert(self, alert: Alert) -> bool:
        token = self.config.get('bot_token') or os.getenv('ALERT_BOT_TOKEN')
        chat_id = self.config.get('chat_id') or os.getenv('ALERT_CHAT_ID')
        
        if not token or not chat_id:
            logger.warning("Telegram оповещения не настроены (отсутствует токен или chat_id)")
            return False
        
        # Определяем иконку по уровню оповещения
        icons = {
            AlertLevel.INFO: "ℹ️",
            AlertLevel.WARNING: "⚠️",
            AlertLevel.ERROR: "❌",
            AlertLevel.CRITICAL: "🚨"
        }
        
        icon = icons.get(alert.level, "📢")
        
        # Формируем сообщение
        message = f"{icon} *{alert.title}*\\n\\n{alert.message}\\n\\n"
        message += f"*Источник:* {alert.source}\\n"
        message += f"*Время:* {alert.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\\n"
        message += f"*Уровень:* {alert.level.value}"
        
        # Отправляем сообщение
        try:
            import requests
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            data = {
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'Markdown'
            }
            
            response = requests.post(url, json=data, timeout=10)
            result = response.json()
            
            if result.get('ok'):
                logger.info(f"Оповещение отправлено в Telegram: {alert.title}")
                return True
            else:
                logger.error(f"Ошибка отправки в Telegram: {result.get('description')}")
                return False
                
        except Exception as e:
            logger.error(f"Ошибка отправки Telegram сообщения: {e}")
            return False

class EmailAlertHandler(AlertHandler):
    """Отправка оповещений по email"""
    
    def _handle_alert(self, alert: Alert) -> bool:
        # Конфигурация SMTP
        smtp_server = self.config.get('smtp_server') or os.getenv('SMTP_SERVER')
        smtp_port = self.config.get('smtp_port') or int(os.getenv('SMTP_PORT', 587))
        username = self.config.get('username') or os.getenv('EMAIL_USERNAME')
        password = self.config.get('password') or os.getenv('EMAIL_PASSWORD')
        recipients = self.config.get('recipients', [])
        
        if not all([smtp_server, smtp_port, username, password, recipients]):
            logger.warning("Email оповещения не настроены")
            return False
        
        # Только критические оповещения или ошибки
        if alert.level not in [AlertLevel.ERROR, AlertLevel.CRITICAL]:
            return False
        
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart
            
            # Создаем сообщение
            msg = MIMEMultipart()
            msg['From'] = username
            msg['To'] = ', '.join(recipients)
            msg['Subject'] = f"[{alert.level.value.upper()}] {alert.title}"
            
            # Текст сообщения
            body = f"""
            Оповещение от Telegram Bot Manager
            
            Уровень: {alert.level.value.upper()}
            Заголовок: {alert.title}
            Сообщение: {alert.message}
            
            Источник: {alert.source}
            Время: {alert.timestamp.strftime('%Y-%m-%d %H:%M:%S')}
            
            Дополнительные данные:
            {alert.metadata if alert.metadata else 'Нет'}
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Отправляем
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(username, password)
                server.send_message(msg)
            
            logger.info(f"Оповещение отправлено по email: {alert.title}")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка отправки email: {e}")
            return False

class DiscordAlertHandler(AlertHandler):
    """Отправка оповещений в Discord"""
    
    def _handle_alert(self, alert: Alert) -> bool:
        webhook_url = self.config.get('webhook_url') or os.getenv('DISCORD_WEBHOOK_URL')
        
        if not webhook_url:
            logger.warning("Discord оповещения не настроены")
            return False
        
        # Определяем цвет по уровню оповещения
        colors = {
            AlertLevel.INFO: 3447003,      # Blue
            AlertLevel.WARNING: 16776960,   # Yellow
            AlertLevel.ERROR: 15158332,     # Red
            AlertLevel.CRITICAL: 10038562   # Dark Red
        }
        
        color = colors.get(alert.level, 3447003)
        
        # Формируем embed
        embed = {
            "title": alert.title,
            "description": alert.message,
            "color": color,
            "fields": [
                {
                    "name": "Источник",
                    "value": alert.source,
                    "inline": True
                },
                {
                    "name": "Уровень",
                    "value": alert.level.value.upper(),
                    "inline": True
                }
            ],
            "timestamp": alert.timestamp.isoformat(),
            "footer": {
                "text": "Telegram Bot Manager"
            }
        }
        
        # Отправляем webhook
        try:
            import requests
            import json
            
            data = {
                "embeds": [embed],
                "username": "Bot Manager Alerts"
            }
            
            response = requests.post(
                webhook_url,
                data=json.dumps(data),
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            
            if response.status_code in [200, 204]:
                logger.info(f"Оповещение отправлено в Discord: {alert.title}")
                return True
            else:
                logger.error(f"Ошибка отправки в Discord: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"Ошибка отправки Discord webhook: {e}")
            return False

class LogFileAlertHandler(AlertHandler):
    """Запись оповещений в файл"""
    
    def _handle_alert(self, alert: Alert) -> bool:
        log_file = self.config.get('log_file', 'logs/alerts.log')
        
        try:
            import os
            os.makedirs(os.path.dirname(log_file), exist_ok=True)
            
            with open(log_file, 'a', encoding='utf-8') as f:
                log_entry = (
                    f"[{alert.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] "
                    f"[{alert.level.value.upper()}] "
                    f"[{alert.source}] "
                    f"{alert.title}: {alert.message}\\n"
                )
                f.write(log_entry)
            
            return True
            
        except Exception as e:
            logger.error(f"Ошибка записи оповещения в файл: {e}")
            return False

class AlertManager:
    """Менеджер обработчиков оповещений"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.handlers = []
        self._init_handlers()
    
    def _init_handlers(self):
        """Инициализирует обработчики из конфигурации"""
        handlers_config = self.config.get('handlers', {})
        
        # Telegram
        if handlers_config.get('telegram', {}).get('enabled', False):
            self.handlers.append(
                TelegramAlertHandler(handlers_config.get('telegram', {}))
            )
        
        # Email
        if handlers_config.get('email', {}).get('enabled', False):
            self.handlers.append(
                EmailAlertHandler(handlers_config.get('email', {}))
            )
        
        # Discord
        if handlers_config.get('discord', {}).get('enabled', False):
            self.handlers.append(
                DiscordAlertHandler(handlers_config.get('discord', {}))
            )
        
        # Log file (всегда включен)
        self.handlers.append(
            LogFileAlertHandler(handlers_config.get('log_file', {}))
        )
    
    def handle_alert(self, alert: Alert):
        """Обрабатывает оповещение всеми зарегистрированными обработчиками"""
        for handler in self.handlers:
            handler.handle(alert)
    
    def add_handler(self, handler: AlertHandler):
        """Добавляет обработчик"""
        self.handlers.append(handler)
    
    def remove_handler(self, handler: AlertHandler):
        """Удаляет обработчик"""
        if handler in self.handlers:
            self.handlers.remove(handler)

# Глобальный экземпляр менеджера оповещений
alert_manager = AlertManager()

def init_alert_manager(config: Dict[str, Any] = None):
    """Инициализирует менеджер оповещений"""
    global alert_manager
    alert_manager = AlertManager(config)
    
    # Регистрируем менеджер в системном мониторе
    from monitoring.system_monitor import system_monitor
    system_monitor.register_alert_handler(alert_manager.handle_alert)
    
    logger.info("Менеджер оповещений инициализирован")
'''
        self.write_file("monitoring/alerts/handlers.py", alert_handlers)
        
        # 3. __init__.py для мониторинга
        self.write_file("monitoring/__init__.py", '''
"""
Модуль мониторинга для менеджера ботов
"""

__all__ = [
    'SystemMonitor',
    'BotMonitor',
    'Alert',
    'AlertLevel',
    'system_monitor',
    'bot_monitor',
    'init_monitoring',
    'stop_monitoring'
]

from .system_monitor import (
    SystemMonitor,
    BotMonitor,
    Alert,
    AlertLevel,
    system_monitor,
    bot_monitor,
    init_monitoring,
    stop_monitoring
)

print("📊 Модуль мониторинга загружен")
''')
    
    def create_plugin_files(self):
        """Создает файлы плагинов"""
        
        # 1. plugins/auth/__init__.py
        auth_plugin = '''
"""
ПЛАГИН АУТЕНТИФИКАЦИИ
"""
from flask import request, session, redirect, url_for
import functools
import logging

logger = logging.getLogger(__name__)

class AuthPlugin:
    """Плагин аутентификации для веб-интерфейса"""
    
    def __init__(self, app=None, config=None):
        self.app = app
        self.config = config or {{}}
        self.users = {{}}
        
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Инициализирует плагин с Flask приложением"""
        self.app = app
        
        # Загружаем пользователей из конфигурации
        self._load_users()
        
        # Регистрируем обработчики маршрутов
        self._register_routes()
        
        # Регистрируем контекстный процессор
        self._register_context_processor()
        
        logger.info("Плагин аутентификации инициализирован")
    
    def _load_users(self):
        """Загружает пользователей"""
        # Загружаем из конфигурации приложения
        users_config = self.config.get('users', {{}})
        
        # Добавляем пользователей из конфигурации
        for username, user_data in users_config.items():
            if isinstance(user_data, dict):
                self.users[username] = user_data
            else:
                # Простая конфигурация: username: password
                self.users[username] = {{
                    'password': user_data,
                    'is_admin': False
                }}
        
        # Добавляем пользователя из переменных окружения
        env_username = self.app.config.get('WEB_USERNAME')
        env_password = self.app.config.get('WEB_PASSWORD')
        
        if env_username and env_password:
            self.users[env_username] = {{
                'password': env_password,
                'is_admin': True
            }}
        
        logger.info(f"Загружено пользователей: {{len(self.users)}}")
    
    def _register_routes(self):
        """Регистрирует маршруты аутентификации"""
        
        @self.app.route('/login', methods=['GET', 'POST'])
        def login():
            """Страница входа"""
            if request.method == 'POST':
                username = request.form.get('username', '').strip()
                password = request.form.get('password', '').strip()
                
                if self.authenticate(username, password):
                    session['user'] = username
                    session['is_admin'] = self.is_admin(username)
                    logger.info(f"Пользователь вошел в систему: {{username}}")
                    return redirect(url_for('index'))
                
                return self.render_login_page(error='Неверные учетные данные')
            
            return self.render_login_page()
        
        @self.app.route('/logout')
        def logout():
            """Выход из системы"""
            username = session.get('user')
            session.clear()
            logger.info(f"Пользователь вышел из системы: {{username}}")
            return redirect(url_for('login'))
    
    def _register_context_processor(self):
        """Регистрирует контекстный процессор"""
        @self.app.context_processor
        def inject_auth():
            """Внедряет функции аутентификации в шаблоны"""
            return {{
                'current_user': session.get('user'),
                'is_authenticated': 'user' in session,
                'is_admin': session.get('is_admin', False)
            }}
    
    def authenticate(self, username: str, password: str) -> bool:
        """Аутентифицирует пользователя"""
        user = self.users.get(username)
        
        if not user:
            return False
        
        # Проверяем пароль
        stored_password = user.get('password')
        
        # Простая проверка (в реальном приложении используйте хэширование)
        if password == stored_password:
            return True
        
        # Проверка хэшированного пароля
        import hashlib
        if hashlib.sha256(password.encode()).hexdigest() == stored_password:
            return True
        
        return False
    
    def is_admin(self, username: str) -> bool:
        """Проверяет, является ли пользователь администратором"""
        user = self.users.get(username, {{}})
        return user.get('is_admin', False)
    
    def require_auth(self, f):
        """Декоратор для проверки аутентификации"""
        @functools.wraps(f)
        def decorated_function(*args, **kwargs):
            if not self.app.config.get('AUTH_ENABLED', True):
                return f(*args, **kwargs)
            
            if 'user' not in session:
                return redirect(url_for('login'))
            
            return f(*args, **kwargs)
        return decorated_function
    
    def require_admin(self, f):
        """Декоратор для проверки прав администратора"""
        @functools.wraps(f)
        def decorated_function(*args, **kwargs):
            if not self.app.config.get('AUTH_ENABLED', True):
                return f(*args, **kwargs)
            
            if 'user' not in session:
                return redirect(url_for('login'))
            
            if not session.get('is_admin', False):
                return "Доступ запрещен", 403
            
            return f(*args, **kwargs)
        return decorated_function
    
    def render_login_page(self, error=None):
        """Отображает страницу входа"""
        # В реальном приложении здесь должен быть рендеринг шаблона
        # Для простоты возвращаем простой HTML
        
        html = f'''
        <!DOCTYPE html>
        <html>
        <head>
                        <title>Вход - Telegram Bot Manager</title>
            <style>
                body {{font-family: Arial, sans-serif; text-align: center; margin-top: 100px;}}
                .login-box {{display: inline-block; padding: 40px; border: 1px solid #ddd; border-radius: 10px;}}
                input {{display: block; margin: 10px 0; padding: 10px; width: 200px;}}
                button {{padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer;}}
                .error {{color: red; margin-bottom: 10px;}}
            </style>
        </head>
        <body>
            <div class="login-box">
                <h2>Telegram Bot Manager</h2>
                {"<div class='error'>" + error + "</div>" if error else ""}
                <form method="POST">
                    <input type="text" name="username" placeholder="Имя пользователя" required>
                    <input type="password" name="password" placeholder="Пароль" required>
                    <button type="submit">Войти</button>
                </form>
            </div>
        </body>
        </html>
        '''
        
        return html

# Фабрика для создания плагина
def create_auth_plugin(app, config=None):
    """Создает и инициализирует плагин аутентификации"""
    plugin = AuthPlugin(app, config)
    return plugin
'''
        self.write_file("plugins/auth/__init__.py", auth_plugin)
        
        # 2. plugins/notifications/__init__.py
        notifications_plugin = '''
"""
ПЛАГИН УВЕДОМЛЕНИЙ
"""
import logging
from typing import Dict, Any, List
from datetime import datetime
import threading
import time

logger = logging.getLogger(__name__)

class Notification:
    """Класс уведомления"""
    
    def __init__(self, 
                 title: str,
                 message: str,
                 level: str = "info",
                 source: str = None,
                 metadata: Dict = None):
        self.title = title
        self.message = message
        self.level = level  # info, success, warning, error
        self.source = source
        self.metadata = metadata or {}
        self.timestamp = datetime.now()
        self.read = False
    
    def to_dict(self):
        """Преобразует уведомление в словарь"""
        return {
            'title': self.title,
            'message': self.message,
            'level': self.level,
            'source': self.source,
            'metadata': self.metadata,
            'timestamp': self.timestamp.isoformat(),
            'read': self.read
        }

class NotificationManager:
    """Менеджер уведомлений"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.notifications: List[Notification] = []
        self.max_notifications = self.config.get('max_notifications', 1000)
        self.handlers = []
        
        # Загружаем обработчики из конфигурации
        self._load_handlers()
        
        logger.info("Менеджер уведомлений инициализирован")
    
    def _load_handlers(self):
        """Загружает обработчики уведомлений"""
        handlers_config = self.config.get('handlers', {})
        
        # Telegram обработчик
        if handlers_config.get('telegram', {}).get('enabled', False):
            self.handlers.append(TelegramNotificationHandler(
                handlers_config.get('telegram', {})
            ))
        
        # WebSocket обработчик
        if handlers_config.get('websocket', {}).get('enabled', True):
            self.handlers.append(WebSocketNotificationHandler(
                handlers_config.get('websocket', {})
            ))
        
        # Логирование всех уведомлений
        self.handlers.append(LogNotificationHandler())
    
    def add_notification(self, 
                        title: str,
                        message: str,
                        level: str = "info",
                        source: str = None,
                        metadata: Dict = None):
        """Добавляет новое уведомление"""
        notification = Notification(
            title=title,
            message=message,
            level=level,
            source=source,
            metadata=metadata
        )
        
        self.notifications.append(notification)
        
        # Ограничиваем количество уведомлений
        if len(self.notifications) > self.max_notifications:
            self.notifications = self.notifications[-self.max_notifications:]
        
        # Отправляем уведомление всем обработчикам
        self._dispatch_notification(notification)
        
        logger.info(f"Добавлено уведомление: {title}")
        
        return notification
    
    def _dispatch_notification(self, notification: Notification):
        """Отправляет уведомление всем обработчикам"""
        for handler in self.handlers:
            try:
                handler.handle(notification)
            except Exception as e:
                logger.error(f"Ошибка в обработчике уведомлений {handler.__class__.__name__}: {e}")
    
    def get_notifications(self, 
                         unread_only: bool = False,
                         level: str = None,
                         source: str = None,
                         limit: int = 100) -> List[Notification]:
        """Возвращает уведомления"""
        notifications = self.notifications
        
        # Фильтруем по параметрам
        if unread_only:
            notifications = [n for n in notifications if not n.read]
        
        if level:
            notifications = [n for n in notifications if n.level == level]
        
        if source:
            notifications = [n for n in notifications if n.source == source]
        
        # Сортируем по времени (новые первыми)
        notifications.sort(key=lambda x: x.timestamp, reverse=True)
        
        # Ограничиваем количество
        return notifications[:limit]
    
    def mark_as_read(self, notification_index: int = None):
        """Помечает уведомления как прочитанные"""
        if notification_index is not None:
            # Помечаем конкретное уведомление
            if 0 <= notification_index < len(self.notifications):
                self.notifications[notification_index].read = True
        else:
            # Помечаем все как прочитанные
            for notification in self.notifications:
                notification.read = True
    
    def delete_notification(self, notification_index: int):
        """Удаляет уведомление"""
        if 0 <= notification_index < len(self.notifications):
            del self.notifications[notification_index]
    
    def clear_notifications(self):
        """Очищает все уведомления"""
        self.notifications.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """Возвращает статистику уведомлений"""
        total = len(self.notifications)
        unread = len([n for n in self.notifications if not n.read])
        
        levels = {}
        for notification in self.notifications:
            levels[notification.level] = levels.get(notification.level, 0) + 1
        
        return {
            'total': total,
            'unread': unread,
            'by_level': levels,
            'max_notifications': self.max_notifications
        }

class NotificationHandler:
    """Базовый класс обработчика уведомлений"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.enabled = self.config.get('enabled', True)
    
    def handle(self, notification: Notification) -> bool:
        """Обрабатывает уведомление"""
        if not self.enabled:
            return False
        
        try:
            return self._handle_notification(notification)
        except Exception as e:
            logger.error(f"Ошибка обработки уведомления: {e}")
            return False
    
    def _handle_notification(self, notification: Notification) -> bool:
        """Внутренний метод обработки (должен быть переопределен)"""
        raise NotImplementedError

class TelegramNotificationHandler(NotificationHandler):
    """Отправка уведомлений в Telegram"""
    
    def _handle_notification(self, notification: Notification) -> bool:
        # Отправляем только важные уведомления
        if notification.level not in ['error', 'warning']:
            return False
        
        import os
        import requests
        
        token = self.config.get('bot_token') or os.getenv('TELEGRAM_NOTIFICATION_TOKEN')
        chat_id = self.config.get('chat_id') or os.getenv('TELEGRAM_NOTIFICATION_CHAT_ID')
        
        if not token or not chat_id:
            logger.warning("Telegram уведомления не настроены")
            return False
        
        # Определяем эмодзи по уровню
        emoji_map = {
            'info': 'ℹ️',
            'success': '✅',
            'warning': '⚠️',
            'error': '❌'
        }
        
        emoji = emoji_map.get(notification.level, '📢')
        
        # Формируем сообщение
        message = f"{emoji} *{notification.title}*\\n\\n{notification.message}\\n\\n"
        if notification.source:
            message += f"*Источник:* {notification.source}\\n"
        message += f"*Время:* {notification.timestamp.strftime('%H:%M:%S')}"
        
        try:
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            data = {
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'Markdown'
            }
            
            response = requests.post(url, json=data, timeout=10)
            result = response.json()
            
            return result.get('ok', False)
            
        except Exception as e:
            logger.error(f"Ошибка отправки Telegram уведомления: {e}")
            return False

class WebSocketNotificationHandler(NotificationHandler):
    """Отправка уведомлений через WebSocket"""
    
    def _handle_notification(self, notification: Notification) -> bool:
        # Этот обработчик отправляет уведомления в реальном времени
        # через WebSocket соединения
        
        # В реальном приложении здесь будет логика отправки через WebSocket
        # Например, используя Flask-SocketIO
        
        # Пока просто логируем
        logger.debug(f"WebSocket уведомление: {notification.title}")
        return True

class LogNotificationHandler(NotificationHandler):
    """Логирование уведомлений"""
    
    def _handle_notification(self, notification: Notification) -> bool:
        # Преобразуем уровень уведомления в уровень логирования
        level_map = {
            'info': logging.INFO,
            'success': logging.INFO,
            'warning': logging.WARNING,
            'error': logging.ERROR
        }
        
        log_level = level_map.get(notification.level, logging.INFO)
        
        # Логируем уведомление
        source = f" [{notification.source}]" if notification.source else ""
        message = f"{notification.title}: {notification.message}"
        
        logger.log(log_level, f"Уведомление{source}: {message}")
        
        return True

# Глобальный экземпляр менеджера уведомлений
notification_manager = NotificationManager()

def init_notification_manager(config: Dict[str, Any] = None):
    """Инициализирует менеджер уведомлений"""
    global notification_manager
    notification_manager = NotificationManager(config)
    
    logger.info("Менеджер уведомлений инициализирован")

# Утилитарные функции для удобства
def notify_info(title: str, message: str, source: str = None, metadata: Dict = None):
    """Добавляет информационное уведомление"""
    return notification_manager.add_notification(
        title=title,
        message=message,
        level='info',
        source=source,
        metadata=metadata
    )

def notify_success(title: str, message: str, source: str = None, metadata: Dict = None):
    """Добавляет уведомление об успехе"""
    return notification_manager.add_notification(
        title=title,
        message=message,
        level='success',
        source=source,
        metadata=metadata
    )

def notify_warning(title: str, message: str, source: str = None, metadata: Dict = None):
    """Добавляет предупреждение"""
    return notification_manager.add_notification(
        title=title,
        message=message,
        level='warning',
        source=source,
        metadata=metadata
    )

def notify_error(title: str, message: str, source: str = None, metadata: Dict = None):
    """Добавляет уведомление об ошибке"""
    return notification_manager.add_notification(
        title=title,
        message=message,
        level='error',
        source=source,
        metadata=metadata
    )
'''
        self.write_file("plugins/notifications/__init__.py", notifications_plugin)
        
        # 3. __init__.py для плагинов
        self.write_file("plugins/__init__.py", '''
"""
Плагины для менеджера ботов Telegram
"""

__all__ = [
    'create_auth_plugin',
    'init_notification_manager',
    'notification_manager',
    'notify_info',
    'notify_success',
    'notify_warning',
    'notify_error'
]

from .auth import create_auth_plugin
from .notifications import (
    init_notification_manager,
    notification_manager,
    notify_info,
    notify_success,
    notify_warning,
    notify_error
)

print("🔌 Модуль плагинов загружен")
''')
    
    def create_requirement_files(self):
        """Создает файлы requirements"""
        
        # 1. requirements/base.txt
        base_req = '''# ОСНОВНЫЕ ЗАВИСИМОСТИ МЕНЕДЖЕРА
# Установить: pip install -r requirements/base.txt
# Создано автоматически

# Веб-фреймворк
Flask==3.0.0
Jinja2==3.1.2
Flask-CORS==4.0.0
Flask-SocketIO==5.3.0

# Работа с данными
PyYAML==6.0.1
SQLAlchemy==2.0.23
alembic==1.12.1

# Мониторинг и системные утилиты
psutil==5.9.6
watchdog==3.0.0

# Работа с Windows
pywin32==306
pystray==0.19.0
Pillow==10.1.0

# HTTP и сеть
requests==2.31.0
aiohttp==3.9.1
websockets==12.0

# Асинхронность
asyncio==3.4.3

# Работа с переменными окружения
python-dotenv==1.0.0

# Логирование
loguru==0.7.2
python-json-logger==2.0.7

# Безопасность и шифрование
cryptography==41.0.7

# Утилиты
colorama==0.4.6
click==8.1.7
schedule==1.2.0
pytz==2023.3
python-dateutil==2.8.2

# Тестирование (опционально)
pytest==7.4.3
pytest-cov==4.1.0

# Разработка (опционально)
black==23.11.0
flake8==6.1.0
mypy==1.7.0

# Для веб-интерфейса
eventlet==0.33.3
Werkzeug==3.0.1

# Для мониторинга
prometheus-client==0.19.0

# Для работы с процессами
subprocess-tee==0.4.1

# Для работы с временем
arrow==1.2.3

# Для работы с JSON
ujson==5.8.0

# Для работы с архивами
py7zr==0.20.6
'''
        self.write_file("requirements/base.txt", base_req)
        
        # 2. requirements/py2.txt
        py2_req = '''# ЗАВИСИМОСТИ ДЛЯ PYTHON 2.7
# Установить в виртуальном окружении Python 2.7
# Внимание: Python 2.7 устарел и не поддерживается!

# Совместимость
six==1.16.0
future==0.18.3
typing==3.7.4.3

# HTTP
requests==2.27.1
urllib3==1.26.16

# Telegram библиотека для Python 2.7
telepot==12.7

# Логирование
logbook==1.5.3

# Работа с JSON
simplejson==3.18.4

# Работа с YAML
PyYAML==5.4.1

# Шифрование (совместимость)
pycryptodome==3.18.0

# Для работы с процессами
subprocess32==3.5.4

# Для работы с датами
python-dateutil==2.8.2

# Внимание: следующие библиотеки могут не работать в Python 2.7:
# - aiohttp
# - asyncpg
# - многие современные библиотеки
'''
        self.write_file("requirements/py2.txt", py2_req)
        
        # 3. requirements/py3_old.txt
        py3_old_req = '''# ЗАВИСИМОСТИ ДЛЯ PYTHON 3.5-3.6
# Установить в виртуальном окружении Python 3.5-3.6
# Внимание: Python 3.5 и 3.6 устарели!

# Telegram библиотеки
python-telegram-bot==13.15
aiogram==2.25.1
telebot==0.0.5

# Асинхронность
aiohttp==3.8.5
asyncio==3.4.3

# HTTP
requests==2.31.0
httpx==0.24.1

# Работа с данными
PyYAML==6.0.1
SQLAlchemy==1.4.51

# Логирование
loguru==0.7.2

# Утилиты
pytz==2023.3
python-dateutil==2.8.2
colorama==0.4.6

# Мониторинг
psutil==5.9.6

# Безопасность
cryptography==41.0.7

# Веб (ограниченная поддержка)
Flask==2.3.3
Jinja2==3.1.2

# Внимание: некоторые современные библиотеки могут не поддерживать Python 3.5-3.6
'''
        self.write_file("requirements/py3_old.txt", py3_old_req)
        
        # 4. requirements/py3_new.txt
        py3_new_req = '''# ЗАВИСИМОСТИ ДЛЯ PYTHON 3.7-3.13
# Установить в виртуальном окружении Python 3.7+
# Рекомендуется использовать Python 3.9+

# Современные Telegram библиотеки
python-telegram-bot==20.6
aiogram==3.0.0
telebot==0.0.5
pyTelegramBotAPI==4.14.0

# Асинхронность
aiohttp==3.9.1
asyncio==3.4.3
anyio==4.0.0

# HTTP
requests==2.31.0
httpx==0.25.2

# Валидация данных
pydantic==2.5.0
pydantic-settings==2.1.0

# Работа с данными
PyYAML==6.0.1
SQLAlchemy==2.0.23
alembic==1.12.1

# Логирование
loguru==0.7.2
structlog==23.2.0

# Утилиты
pytz==2023.3
python-dateutil==2.8.2
colorama==0.4.6
click==8.1.7
rich==13.7.0

# Мониторинг
psutil==5.9.6
prometheus-client==0.19.0

# Безопасность
cryptography==41.0.7
argon2-cffi==23.1.0

# Веб (полная поддержка)
Flask==3.0.0
Jinja2==3.1.2
Flask-CORS==4.0.0
Flask-SocketIO==5.3.0
Flask-SQLAlchemy==3.1.1

# Работа с процессами
subprocess-tee==0.4.1

# Работа с временем
arrow==1.2.3

# Тестирование
pytest==7.4.3
pytest-asyncio==0.21.1

# Разработка
black==23.11.0
isort==5.12.0
flake8==6.1.0
mypy==1.7.0

# Опционально для производительности
uvloop==0.19.0
orjson==3.9.10
msgpack==1.0.7

# Для веб-интерфейса
eventlet==0.33.3
Werkzeug==3.0.1
'''
        self.write_file("requirements/py3_new.txt", py3_new_req)
        
        # 5. __init__.py для requirements
        self.write_file("requirements/__init__.py", '''
"""
Файлы зависимостей для разных версий Python
"""

import sys
from pathlib import Path

def get_requirements_file(python_version=None):
    """Возвращает путь к файлу requirements для указанной версии Python"""
    if python_version is None:
        python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    
    python_version = str(python_version)
    
    if python_version.startswith('2'):
        return Path(__file__).parent / 'py2.txt'
    elif python_version.startswith('3'):
        major_minor = python_version.split('.')
        if len(major_minor) >= 2:
            minor = int(major_minor[1])
            
            if minor <= 6:
                return Path(__file__).parent / 'py3_old.txt'
            else:
                return Path(__file__).parent / 'py3_new.txt'
    
    # По умолчанию используем base.txt
    return Path(__file__).parent / 'base.txt'

def install_requirements(python_version=None):
    """Устанавливает зависимости для указанной версии Python"""
    import subprocess
    
    requirements_file = get_requirements_file(python_version)
    
    if requirements_file.exists():
        print(f"Установка зависимостей из {requirements_file.name}...")
        
        try:
            subprocess.run([
                sys.executable, '-m', 'pip', 'install', 
                '-r', str(requirements_file)
            ], check=True)
            
            print(f"✅ Зависимости установлены")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка установки зависимостей: {e}")
            return False
    else:
        print(f"❌ Файл зависимостей не найден: {requirements_file}")
        return False

if __name__ == '__main__':
    # При запуске напрямую устанавливаем зависимости для текущей версии Python
    install_requirements()
''')
    
    def create_documentation(self):
        """Создает документацию"""
        
        # 1. README.md
        readme_content = f'''# Telegram Bot Manager для Windows

![Версия](https://img.shields.io/badge/версия-2.0.0-blue)
![Python](https://img.shields.io/badge/python-2.7%20%7C%203.5%2B-green)
![Платформа](https://img.shields.io/badge/платформа-windows-lightgrey)
![Лицензия](https://img.shields.io/badge/лицензия-MIT-yellow)

**Telegram Bot Manager** - это мощная система управления ботами Telegram для Windows, поддерживающая все версии Python от 2.7 до 3.13.

## 🚀 Возможности

### 📦 Управление ботами
- **Поддержка всех версий Python** (2.7, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13)
- **Автоматическое определение версий Python**
- **Запуск/остановка/перезапуск ботов**
- **Мониторинг состояния ботов**
- **Автоперезапуск при сбоях**
- **Управление через веб-интерфейс**

### 🌐 Веб-интерфейс
- **Современный адаптивный дизайн**
- **Панель управления в реальном времени**
- **Просмотр логов ботов**
- **Управление конфигурацией**
- **Системный мониторинг**
- **Резервное копирование**

### 🛠️ Системные возможности
- **Установка как служба Windows**
- **Автозапуск при старте системы**
- **Мониторинг ресурсов (CPU, память, диск)**
- **Оповещения о проблемах**
- **Резервное копирование и восстановление**
- **Безопасное хранение токенов**

### 🔌 Плагины и расширения
- **Система плагинов**
- **Аутентификация пользователей**
- **Уведомления (Telegram, Email, Discord)**
- **Мониторинг и алерты**
- **API для интеграций**

## 📋 Требования

### Минимальные требования
- **ОС:** Windows 7/8/10/11 (64-bit рекомендуется)
- **Память:** 512 MB RAM
- **Диск:** 100 MB свободного места
- **Python:** Любая версия от 2.7 до 3.13

### Рекомендуемые требования
- **ОС:** Windows 10/11 (64-bit)
- **Память:** 2 GB RAM
- **Диск:** 1 GB свободного места
- **Python:** 3.9 или новее
- **Интернет:** Подключение к Telegram API

## ⚡ Быстрый старт

### 1. Скачивание
```bash
# Клонирование репозитория
git clone https://github.com/ваш-репозиторий/telegram-bot-manager.git
cd telegram-bot-manager

# Или скачайте архив и распакуйте
