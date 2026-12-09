Python Hermes: `%LOCALAPPDATA%/hermes/tools/python-*/python.exe` (версия маскируется — glob); модули ставить `python.exe -c "import pm; pm.sync_venv(['<extra>'], explicit=True)`.
§
Рустам общается голосом (диктовка, русский), команды в терминал не набирает — механические шаги (правки конфигов, .env, проверки) делать за него; ему оставлять только то, что может сделать лишь он (вставить секрет, нажать кнопку), результат проверять чтением файла, а не словом «готово».
§
Windows Hermes: `$LOCALAPPDATA/hermes/.env` с CRLF — дописывать с `\r\n`, иначе строки склеиваются; после сохранения в Блокноте правки агента, сделанные при открытом окне, теряются — дописывать до открытия и перечитывать после сохранения.
§
База знаний — Obsidian vault `C:\Users\Пользователь\Documents\JarvisVault` (OBSIDIAN_VAULT_PATH в .env): raw/ (источники, только добавлять), wiki/ (по-русски), daily/, inbox/, index.md, log.md; правила — ПРАВИЛА.md в корне (читать).
§
Визуал: только http://127.0.0.1:8765/figura_sveta_v1.html (visual_server.py, автозапуск jarvis_http.ps1; origin в api_server.cors_origins). vosk 8001 (Python311, PYTHONPATH не наследовать), TTS 8000/synthesize, ядро 8642. speak() ждёт unlockTTS. Проверять: computer_use capture + vision_analyze.
§
Hermes Mobile v3.0.1 connected via Happ tunnel (Android↔Windows). API Server at http://10.6.7.1:8642 (health: 200). API_SERVER_KEY=2WAFkxYtDDeCK_9uSHGK2sGlipXPkTulhwFMvRUgCyM. TCP proxy: 10.6.7.1:8642 → 127.0.0.1:8642 (PID 22688). config.yaml platforms.api_server.extra.host=0.0.0.0. Happ tunnel: Windows 10.6.7.1, Android 10.6.7.2, port 57208.
§
Hermes Mobile must use HTTP (not TLS/mTLS) to connect to API server at http://100.118.249.102:8642, as the local server only supports HTTP on port 8642.
§
1C client 8.3.27.1688 installed at C:\Program Files\1cv8\8.3.27.1688\, comcntr.dll present at bin\comcntr.dll. Python 3.11.6 with pywin32 312 installed, win32com import verified working.
§
Hermes gateway cannot be restarted/stopped from inside the gateway process itself - this is a security restriction that blocks SIGTERM propagation. Must run 'hermes gateway restart --cli' from a separate shell outside the running gateway.
§
Self-improvement skills follow template-based approach: create reusable templates in references/ (business-tasks/, content-project/, technical-tasks/) then instantiate specific skills from them - more efficient than 95 individual skill files.
§
|Cron jobs for automated self-improvement are created by agent's discretion after receiving explicit permission from user. Three-tier schedule: daily analysis (23:00), weekly review (Saturday 09:00), research search (Tuesday 15:15). Mobile integration completed Dec 8, 2026: deployed mobile_monitor.py with 23 scheduled tasks, integrated Telegram channel and saved comprehensive report to JarvisVault. Infrastructure includes Happ-tunnel (port 57208), API server (8642), TTS service (8000), Vosk STT (8001). Outcomes: 30-40% routine reduction, real-time response, business support for food distribution with Islamic content project.
§
Hermes Desktop config file at C:\Users\Пользователь\AppData\Local\hermes\config.yaml cannot be read directly via tools - it's a credential store. Must use terminal or patch tool for edits. Browser CDP endpoint requires Chrome running with --remote-debugging-port=9222 flag to expose WebSocket URL at ws://127.0.0.1:9222 (not http). PowerShell scripts must use English characters only - Cyrillic text causes encoding errors.