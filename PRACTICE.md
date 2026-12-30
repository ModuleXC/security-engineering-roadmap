# Практика и инструменты

[Главная](README.md) · [Свой стенд](lab/README.md) · [Календарь](START.md) · [Стандарты](SOURCES.md)

**Перед практикой** выбери [свой стенд для каждой из восьми тем](lab/stands.md). В [разборе Конституции Украины](guide/constitution-ua.md) можно быстро сверить границы проверки, работу с журналами и право публикации.

**Если есть 20 минут**, начни с [Wireshark и двух DNS-запросов](lab/README.md#dns). **Если есть вечер**, пройди [Networking Concepts](https://tryhackme.com/room/networkingconcepts) и объясни, какие слои видны в учебном файле. **Если интернет пропал**, запусти [викторину Wi‑Fi](lab/README.md#wifi) и [тесты прав](lab/README.md#a).

Названия курсов и инструментов оставлены на английском, чтобы их легко найти в интерфейсе. У платформ меняются цены и состав подписок. Для каждого блока есть путь без обязательной покупки. В браузерные редакторы вставляй только придуманные примеры.

## 01 · TryHackMe, сети и ОС

[Виртуальный Wi‑Fi](lab/stands.md#r8) — настройки в эмуляторе TP-Link, DHCP в Cisco Packet Tracer и диагностика на восьми офлайн-карточках.

| Куда идти | Что выбрать | Результат |
|---|---|---|
| [TryHackMe · Pre Security](https://tryhackme.com/path/outline/presecurity) | Только пробелы по входной проверке | Схема уровней сети и пути запроса |
| [TryHackMe · Cyber Security 101](https://tryhackme.com/path/outline/cybersecurity101) | Разделы по ОС и защитному мониторингу | Два примера событий и ограничений |
| [Networking Concepts](https://tryhackme.com/room/networkingconcepts) | Сети, протоколы, адресация | Своими словами объяснить маршрут между подсетями |
| [Linux Fundamentals 1](https://tryhackme.com/room/linuxfundamentalspart1) и [Windows Fundamentals 1](https://tryhackme.com/room/windowsfundamentals1xbx) | Сравнить пользователей, файлы и процессы | Две колонки различий |
| [Wireshark · The Basics](https://tryhackme.com/room/wiresharkthebasics) | Интерфейс и разбор готового файла | Краткая заметка по обмену |
| [CS50’s Introduction to Cybersecurity](https://cs50.harvard.edu/cybersecurity/) | Лекции для повторения на английском | Пересказ одного понятия за минуту |

У [TryHackMe](https://tryhackme.com/pricing) смешанная модель доступа. При проверке 30 декабря 2026 года комната Wireshark The Basics была отмечена Premium/Max. Вместо покупки пригодятся [Wireshark](https://www.wireshark.org/download.html), [руководство](https://www.wireshark.org/docs/wsug_html_chunked/), [справочник фильтров](https://www.wireshark.org/docs/dfref/) и [собственный PCAP](lab/queue-demo.pcap). У Wireshark есть [коллекция учебных записей](https://wiki.wireshark.org/SampleCaptures). Для начала хватит DNS.

Если хочется подтянуть английский, выпиши *frame*, *resolver*, *lease*, *trust boundary*, *effective permissions*. К каждому слову приложи наблюдение из собственной работы.

## 02–04 · AppSec, API и ревью

| Инструмент | На чём потренироваться | Вариант без подписки |
|---|---|---|
| [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/) | Потоки и границы доверия очереди | Схема на бумаге и [карточка](templates/threat-model.md) |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Бесплатные учебные материалы о контроле доступа, сессиях и бизнес-логике. После темы сформулируй защитное требование для своего кода | Открытые материалы Academy и [лаборатория A](lab/README.md#a) |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Выбери один совет по сессиям и привяжи к автотесту | Открытый справочник |
| [Semgrep Playground](https://semgrep.dev/playground) | Разбор предупреждения на синтетическом фрагменте | [Bandit](https://bandit.readthedocs.io/en/latest/) локально для своего Python-кода |
| [AddressSanitizer](https://learn.microsoft.com/en-us/cpp/sanitizers/asan) | Проверка учебного декодера C++ на корректность работы с памятью | [Документация Clang](https://clang.llvm.org/docs/AddressSanitizer.html) и тесты границ |
| [GitHub Skills](https://github.com/skills) | Курс [Review pull requests](https://github.com/skills/review-pull-requests) | Сравни два локальных коммита и заполни [ревью](templates/review.md) |

## 05–06 · Поставка, доступ и рабочая станция

- [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use) — составь таблицу разрешений каждой стадии. [OpenSSF Scorecard](https://github.com/ossf/scorecard) — выбери две проверки процесса и объясни их пределы. Самостоятельный вариант — проверить схему своего релиза по [листу допуска](templates/release.md).
- [Microsoft Learn · Security, compliance and identity](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/) — сравни подтверждение личности и авторизацию. Нанеси оба решения на один запрос.
- [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) — изучи открытие файла собственным учебным процессом. [Autoruns](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns) — разберись в категориях автозапуска в режиме просмотра. Установки и изменения системных настроек для зачёта не нужны.
- [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) — сопоставь событие процесса с данными приложения. Если Sysmon не установлен, начни со схемы события в документации.

## 07–08 · SOC, обнаружение и расследования

**[Маршрут Blue Team](guide/blue-team.md#training)** — от журналов входа до решения о выдаче файла. [Офлайн-модель](guide/blue-team.md#demo) проверяет, что осталось у сборщика при потере локальной копии, и как отреагирует политика выдачи.

| Площадка | Первое действие | Доступ и альтернатива |
|---|---|---|
| [TryHackMe · SOC Level 1](https://tryhackme.com/path/outline/soclevel1) | Выбери блок анализа журналов | Часть контента может требовать подписки. Альтернатива — [события очереди](lab/README.md#b) |
| [LetsDefend](https://letsdefend.io/) | SOC Fundamentals, затем Network Fundamentals | На странице есть бесплатные вводные курсы |
| [CyberDefenders](https://cyberdefenders.org/blueteam-ctf-challenges/) и [Blue Team Labs Online](https://blueteamlabs.online/) | Одно доступное упражнение на анализ журнала или готовой трассы | Проверь доступ до начала. Для офлайн-версии используй [инцидент в главе 08](guide/08-response.md) |
| [Splunk](https://www.splunk.com/en_us/training/free-courses/overview.html) | Вводный бесплатный курс по поиску | Локальная сводка SQLite на тех же событиях |
| [Microsoft Learn · Kusto](https://learn.microsoft.com/en-us/training/paths/sc-200-utilize-kql-for-azure-sentinel/) | Сгруппируй синтетические события по источнику | Для чтения модулей не разворачивай платный Sentinel |
| [Sigma](https://sigmahq.io/sigma-specification/) | Опиши источник и обязательные поля одного правила | Бумажный разбор со случаями ложного сигнала |

Для углубления — [Autopsy](https://www.autopsy.com/) для анализа учебного образа диска и [Volatility 3](https://volatility3.readthedocs.io/en/latest/) для понимания структуры учебного снимка памяти. Снимки реальных устройств могут содержать закрытые данные. Для основного маршрута достаточно синтетического инцидента.

## 09–12 · Облако, архитектура и AI Security

| Ресурс | Результат практики |
|---|---|
| [Docker Workshop](https://docs.docker.com/get-started/workshop/) и [Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/) | Описать границы контейнера, назначение роли и тома. Достаточно локальной схемы |
| [AWS Skill Builder](https://skillbuilder.aws/) и [IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) | Выбрать вводные материалы и оценить роли на бумаге. Не создавай оплачиваемые ресурсы ради упражнения |
| [OWASP SAMM](https://owaspsamm.org/model/) | Одно изменение процесса ревью, ответственный и проверка эффекта |
| [PyTorch · Serialization](https://docs.pytorch.org/docs/stable/notes/serialization) | Указать, какие проверки нужны до загрузки весов |
| [Hugging Face · Dataset Cards](https://huggingface.co/docs/hub/datasets-cards) и [Model Cards](https://huggingface.co/docs/hub/model-cards) | Составить обе карточки локально. Публикация набора не требуется |
| [OWASP GenAI](https://genai.owasp.org/llm-top-10/) | Выбрать два риска инференса и привязать каждый к тесту |
| [DOU](https://jobs.dou.ua/) | Сверить требования пяти вакансий с доказательствами из [трекера](PROGRESS.md) |

**Правило выбора.** Одной площадки на неделю достаточно. Сначала сохрани проверяемый результат. Меняй инструмент, когда можешь объяснить, какую новую информацию надеешься получить.

<a id="advanced-tools"></a>

## E–G · инструменты Reverse Engineering, Malware Analysis и DFIR

Проверены официальные страницы 30 декабря 2026 г. Цены обозначены моделью доступа, а не рекламной ценой; подписки, регионы и доступность комнат меняются. Windows 11 + WSL2 — базовая конфигурация. WinDbg/Sysinternals для Windows; GDB/GCC/LLVM удобно в WSL. Не ставь всё сразу: сначала один набор для E, затем F и G. Все обязательные Python-лабы бесплатны, без регистрации или сети.

| Инструмент и официальная страница | Назначение | Сложность | Цена | ОС / доступ | Практика |
|---|---|---|---|---|---|
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Дизассемблирование, декомпиляция | Средняя–высокая | Бесплатно, open source | Windows, Linux, macOS; JDK по релизу | A06: сравнить свой код и декомпиляцию |
| [Compiler Explorer](https://godbolt.org/) | Сравнение compiler output | Начальная–средняя | Бесплатный веб, поддержка добровольная | Браузер Windows/Linux/macOS | A01/A04: сравнить ABI и флаги, только учебный код |
| [WinDbg](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/) | Отладка, анализ сбоя | Средняя–высокая | Бесплатный инструмент Microsoft | Windows, x64/ARM64 по версии | A02/A07: стек своего процесса |
| [GDB](https://sourceware.org/gdb/) | Отладка C/C++ | Средняя | Бесплатно, GPL | Linux/Unix; Windows через подходящие сборки, WSL рекомендован | A02/A07: breakpoint, step, backtrace |
| [LLVM](https://llvm.org/docs/GettingStarted.html) | Compiler toolchain, IR, object utilities | Средняя–высокая | Бесплатно, open source | Windows, Linux, macOS | A05/A08: llvm-objdump, сравнение своего PE/ELF и сборок |
| [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) | Наблюдение Windows | Начальная–средняя | Бесплатные утилиты Microsoft | Windows (отдельные утилиты имеют собственные требования) | A11/A18: Process Monitor на собственном benign-процессе |
| [Wireshark](https://www.wireshark.org/download.html) | Офлайн сетевые трассы | Начальная–средняя | Бесплатно, open source | Windows, Linux, macOS | A22: [учебный DNS PCAP](lab/README.md#dns), capture не нужен |
| [Autopsy](https://www.autopsy.com/download/) | Анализ файловых и дисковых образов | Средняя | Бесплатное open-source ядро | Windows installer; Linux/macOS ZIP с отдельной настройкой | A20: [свой FAT12-образ](lab/advanced/README.md#g) |
| [Volatility 3](https://volatility3.readthedocs.io/en/stable/) | Анализ памяти по слоям и символам | Высокая | Бесплатно, open source | Python CLI на совместимой ОС; Windows/Linux images, macOS support не активно поддерживается | A21: проверенный безопасный снимок, символы, process list; иначе синтетический список |
| [YARA](https://yara.readthedocs.io/en/stable/gettingstarted.html) | Сопоставление байтов с правилами | Средняя | Бесплатно, open source | Windows, Linux, macOS | A13: два текстовых маркера, boundary test |
| [Sigma](https://sigmahq.io/sigma-specification/) / [pySigma](https://github.com/SigmaHQ/pySigma) | Переносимые правила логов | Средняя | Открытая спецификация, свободный инструментарий; backend может быть платным | Python Windows/Linux/macOS, backend по выбору | A14: вымышленный процесс и mapping полей |
| [TryHackMe](https://tryhackme.com/pricing) | Управляемые уроки | Начальная–высокая | Free (ограниченный доступ), Premium/Max | Браузер, требования комнаты различаются | Выбрать защитное чтение SOC или ОС, безопасный готовый лог |
| [CyberDefenders](https://cyberdefenders.org/pricing/) | Blue Team / DFIR cases | Средняя–высокая | Community/free subset + платные Pro/Business | Браузер; часть задач требует локального инструмента | Анализ безопасной сетевой трассы или синтетических событий |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Расследования и артефакты | Средняя–высокая | [Free и Pro](https://support.blueteamlabs.online/hc/en-gb/articles/27488518976412-Getting-Started-with-BTLO) | Браузер/локальные инструменты по задаче | Анализ безопасного логового кейса, краткий отчёт |

Дополнительно: [Intel SDM](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html), [Microsoft x64 ABI](https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention), [ELF ABI](https://refspecs.linuxfoundation.org/elf/index.html), [NIST CFReDS](https://cfreds.nist.gov/), [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final), [CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html). Сначала выбирай конкретное упражнение, затем ресурс. Из публичных полигонов и CFReDS не скачивай неизвестные образцы: проверяй описание материала и условия, используй только заведомо безопасные логовые/сетевые/учебные задания. Если такой выбор недоступен, пройди [офлайн-практику](lab/advanced/README.md). Никакой подписки для выполнения тестов репозитория не требуется.


<a id="role-tools"></a>

## Инструменты расширенных веток

Всё основное доступно самостоятельно и бесплатно; не требуется настоящая инфраструктура. Указана сложность для студента после базовых глав. У платных сервисов условия меняются, в программе они не обязательны.

| Инструмент / ресурс | Назначение | Уровень | Стоимость / среда | Опыт |
|---|---|---|---|---|
| [Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer) | Симуляция топологий | Начальная–средняя | Бесплатное обучение; Windows/Linux/macOS по версии, может требоваться аккаунт | N01–N10 / J |
| [Wireshark](https://www.wireshark.org/docs/wsug_html_chunked/) | Офлайн пакетный разбор | Средняя | Бесплатно; Windows/Linux/macOS | N07, J |
| [capa](https://github.com/mandiant/capa) | Классификация возможностей по признакам файла | Средняя–высокая | Open source, Windows/Linux/macOS по сборке | MA04, **свой benign-бинарник**, сверка вывода |
| [NIST testing guide](https://csrc.nist.gov/pubs/sp/800/115/final) / [ATT&CK](https://attack.mitre.org/) | ROE и контекст наблюдений | Средняя | Бесплатные документы, браузер | H, RTO01/06 |
| [SPDX](https://spdx.dev/) / [SLSA](https://slsa.dev/spec/v1.2/) | SBOM и происхождение артефактов | Средняя–высокая | Открытые спецификации, браузер | DS04/06, K |
| [Trivy](https://aquasecurity.github.io/trivy/) | Проверка конфигураций и зависимостей | Средняя | Open source; CLI по поддерживаемой сборке, WSL2 подходит для benign-проекта | DS07, ручное подтверждение findings |
| [Sigstore](https://docs.sigstore.dev/) | Подпись и проверка provenance | Средняя–высокая | Open source; CLI по версии, документация в браузере | DS06: теория и локальный manifest, без внешней публикации |
| [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Безопасность CI | Средняя | Документация бесплатна; hosted runtime зависит от тарифов, локальные тесты бесплатны | DS02/08/10 |
| [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) / [Azure](https://learn.microsoft.com/en-us/azure/security/fundamentals/) | Identity и ответственность | Средняя–высокая | Документация бесплатна, браузер; ресурсы могут стоить денег, не создавать | CL01–04, L |
| [Kubernetes Security](https://kubernetes.io/docs/concepts/security/) / [Terraform](https://developer.hashicorp.com/terraform/language) | Review деклараций | Средняя–высокая | Бесплатная документация, браузер; локальное чтение YAML/HCL | CL05/06, DS07; не выполнять apply |

[Кейсы H–L](lab/roles/README.md) — пять рабочих заданий с эталонными ожиданиями и офлайн-тестами. [Границы практики](guide/constitution-ua.md#wifi) обязательны.

## Два задания для самопроверки

- [MA05 · TrainingViewer](lab/roles/evidence.md#viewer). Python 3.11+ и компилятор C++17. В Windows используй [командную строку разработчика MSVC](https://learn.microsoft.com/en-us/cpp/build/building-on-the-command-line), в Linux или WSL2 — GCC либо Clang. Подойдут уже установленные инструменты.
- [CL06 · проверка конфигурации S3](lab/roles/evidence.md#s3). Локальное упражнение требует только Python. При желании сравни видимые поля в предоставленной лаборатории [AWS Educate](https://aws.amazon.com/education/awseducate/) в браузере. Для бесплатной учебной площадки нужна регистрация. Ключи личного аккаунта AWS не используются.
