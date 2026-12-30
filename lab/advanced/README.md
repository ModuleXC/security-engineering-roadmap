# Лаборатории E–G · низкоуровневые системы, обнаружение, DFIR

[Лаборатория A–D](../README.md) · [Трек](../../guide/specializations/README.md) · [Законодательство Украины](../../guide/constitution-ua.md#wifi)

Все данные вымышлены. Никаких вредоносных образцов, запуска неизвестных файлов, сетевых тестов или реальных дампов. Python 3.11+ без внешних библиотек. Из корня репозитория:

```console
python -B -m unittest discover -s lab -v
```

<a id="e"></a>

## E · собственный бинарник и численное ядро

[Исходник C++](reduce.cpp) · [Ограниченный читатель заголовка](binary_intro.py) · [Тесты](test_binary_intro.py)

В MSVC **x64 Native Tools Command Prompt** (с установленным компилятором C++ и Windows SDK), из корня:

```bat
mkdir local
cl /nologo /std:c++20 /EHsc /Od /Zi /Fo:local\reduce-debug.obj /Fd:local\reduce-debug.pdb /Fe:local\reduce-debug.exe lab\advanced\reduce.cpp
cl /nologo /std:c++20 /EHsc /O2 /Fo:local\reduce-release.obj /Fd:local\reduce-release.pdb /Fe:local\reduce-release.exe lab\advanced\reduce.cpp
local\reduce-debug.exe
local\reduce-release.exe
python -B lab/advanced/binary_intro.py local/reduce-release.exe
```

В WSL2 Ubuntu (установленные g++ и binutils):

```sh
mkdir -p local
g++ -std=c++20 -O0 -g lab/advanced/reduce.cpp -o local/reduce-debug
g++ -std=c++20 -O2 lab/advanced/reduce.cpp -o local/reduce-release
./local/reduce-debug
./local/reduce-release
python3 -B lab/advanced/binary_intro.py local/reduce-release
readelf -h local/reduce-release
```

Ожидаемое stdout обеих собственных сборок — `14 4294967294 0`, exit 0. Сумма расширяется до int64; количество элементов в примере ограничено, чтобы сумма int32 помещалась в int64. Оптимизация не должна менять контракт. Этот пример не является benchmark: для измерения скорости создай отдельный контролируемый тест. Сравни ассемблер и наблюдение в Ghidra/WinDbg/GDB. Для просмотра только собственного бинарника: `llvm-objdump -d local/reduce-release.exe` (Windows) или `llvm-objdump -d local/reduce-release` (WSL). Читатель различает ограниченные заголовки PE32+ и ELF64 little-endian, не подтверждает валидность, безопасность или возможность исполнения. В тестах представлены только заголовки без кода.

**Самостоятельно:** добавь отрицательные и граничные входы, проверь sanity check, объясни тип результата на английском. Не передавай приватный код в веб-компилятор.

<a id="f"></a>

## F · безвредный триаж, YARA и Sigma

[Модель и готовый вымышленный отчёт](triage.py) · [Тесты](test_triage.py) · [YARA](training-marker.yar) · [Sigma](training-process.yml)

```console
python -B lab/advanced/triage.py
```

Создай два текстовых файла (никакого исполняемого содержимого) в игнорируемой папке local: positive.txt с текстом TRAINING_CASE_42 REVIEW_FIXTURE, negative.txt только с TRAINING_CASE_42. Правило YARA требует оба маркера и размер меньше 4096 байт. При наличии официального YARA CLI выполни в корне:

```console
yara lab/advanced/training-marker.yar local/positive.txt
yara lab/advanced/training-marker.yar local/negative.txt
```

Первый вывод содержит имя правила, второй не содержит совпадения. Sigma принимает вымышленные записи категории process_creation, продукт windows: Image заканчивается на `\TrainingViewer.exe`, CommandLine содержит `--training-review`. Положительный пример — в REPORT; отрицательный — тот же доброкачественный учебный процесс без маркера. Никакого запуска процесса для подгонки правила не требуется. Сверь правило с синтетическими данными в поддерживаемом тестовом backend с соответствующим mapping полей, если он есть. Сравни результаты с reference model; Python-тесты не являются проверкой реального Sigma-конвертера или YARA-движка. Отдельно проверяй missing fields как unknown, а не “false negative” без разметки.

**Самостоятельно:** ещё три карточки и confusion matrix, раздели уверенность и тяжесть, составь краткий triage report. Не объявляй маркер реальным IOC.

<a id="g"></a>

## G · доказательства и хронология

[Модель](dfir.py) · [Тесты](test_dfir.py) · [Генератор безвредного FAT12-образа](make_demo_image.py) · [Тесты образа](test_demo_image.py)

```console
python -B lab/advanced/dfir.py
python -B lab/advanced/make_demo_image.py
```

Первый скрипт выводит реестр одной учебной записи, проверку изменённой копии (false), UTC интервалы событий, связь build/review (uncertain), review/collector (before) и missing source delivery. Хронология отсортирована для чтения, но пересекающиеся интервалы не доказывают порядок. Вымышленный список процессов не является дампом памяти.

Второй скрипт создаёт **обычный файл** local/advanced-demo.img (1 474 560 байт, не для загрузки). Он содержит два текстовых файла CASE.TXT и NOTE.TXT, фиксированные учебные даты; выводит их SHA-256, размер и SHA-256 образа. Повторный запуск не перезаписывает файл. Сохрани хеш оригинала, скопируй в local/advanced-demo-copy.img и проверь совпадение. В Autopsy создай новый локальный учебный case, выбери Disk Image/Data Source и рабочую копию. Отключи не относящиеся к заданию ingest-модули и не запускай найденные файлы. Найди оба имени, сравни размеры/хеши и метаданные с выводом генератора. Оригинал после анализа должен иметь тот же хеш. Это простой FAT12 без специально удалённых файлов, не настоящий инцидент. При невозможности использовать Autopsy не считай его освоенным по Python-тестам.

Из [существующего PCAP](../queue-demo.pcap) извлеки две DNS-пары по [инструкции](../README.md#dns). Используй только офлайн-файл. Для memory analysis — сначала [A21](../../guide/specializations/06-dfir-response.md), только подходящий безопасный учебный образ и проверенный хеш.

**Самостоятельно:** список передачи оригинал/копия: ID, кто, UTC, операция, хеш, назначение; добавь событие с часами другой зоны и пересечением интервалов. Подготовь [отчёт](../../templates/incident.md) с явными пробелами и последующей проверкой. Это учебная модель, не судебная система хранения доказательств.
