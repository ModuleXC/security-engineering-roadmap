# Источники и редакции

[Главная](README.md) · [Где практиковаться](PRACTICE.md) · [Соответствие исходным фазам](TRACKS.md)

**Дата сверки — 30 декабря 2026 года.** В таблице указаны ориентиры для учебных работ. При обновлении сверяй номер и статус документа с сайтом издателя. Не смешивай цифры из разных редакций. Исходные рекомендации в этом репозитории написаны заново.

## Украина и работа с журналами

- [Конституция Украины](https://data.rada.gov.ua/ogd/zak/perv/text/d12934.htm) и [семь случаев для разработчика](guide/constitution-ua.md). В каждом случае отдельно указаны применимые кодексы, законы или условия проверки. Перед реальным действием проверь редакцию на нужную дату.
- [Рекомендации по сбору журналов](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection) и [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) — поля, защита, время и независимые источники. [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) иллюстрирует удержание версий в [практике Blue Team](guide/blue-team.md#archive).
- [Официальные руководства для стендов](lab/stands.md) привязаны к упражнениям R1–R8. Описание симулятора не подтверждает свойства реальной сети.

## Приложения и выпуск ПО

| Источник | Используемая редакция | Что взять в работу |
|---|---|---|
| [OWASP Top 10](https://owasp.org/Top10/2025/) | 2025 вместо 2021 | Карта рисков. Включены A03 про цепочку поставки и A10 про обработку исключительных ситуаций |
| [OWASP ASVS](https://asvs.owasp.org/) · [данные требований](https://github.com/OWASP/ASVS/blob/master/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.flat.legacy.json) | 5.0.0 | Проверяемое требование и свидетельство. Сохраняй версию вместе с ID |
| [OWASP API Security](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) | 2023 | Различай API1 — объект, API3 — поля, API5 — функция |
| [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) | Опубликованная 4.2 | Термины для плана проверок. Рабочая редакция сайта может меняться |
| [OWASP SAMM](https://owaspsamm.org/model/) | Модель 2-го поколения | Зрелость процесса. Выбери одну практику и следующий достижимый шаг |
| [NIST SSDF](https://csrc.nist.gov/projects/ssdf/publications) | [1.1, финальная](https://csrc.nist.gov/pubs/sp/800/218/final) · [1.2, проект](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) | Сверяй защищённую разработку с опубликованной версией. Изменения проекта отмечай отдельно |
| [SLSA](https://slsa.dev/spec/v1.2/) | 1.2 | Опиши происхождение сборки. Уровень подтверждается всем набором условий |
| [IETF RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) | OAuth 2.0 Security BCP, январь 2025 | Основание решений о сеансах авторизации и клиентских приложениях |
| [NIST SP 800-63B-4](https://csrc.nist.gov/pubs/sp/800/63/b/4/final) | Июль 2025 | Аутентификаторы, аутентификация и восстановление |

## Эксплуатация и реагирование

| Источник | Редакция | Что взять в работу |
|---|---|---|
| [MITRE ATT&CK · Version History](https://attack.mitre.org/resources/versions/) | v20.2 на дату сверки вместо v14 | Версия описания поведения, источник события и утверждение, которое можно проверить |
| [NIST CSF](https://www.nist.gov/cyberframework) | 2.0 | Управление, идентификация, защита, обнаружение, реагирование и восстановление |
| [NIST SP 800-61](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Rev. 3 вместо Rev. 2 | Роль подготовки, расследования и обратной связи в управлении рисками |
| [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | Rev. 5, см. дополнения Release 5.2.0 | Каталог мер. Не каждое требование относится к учебному приложению |
| [FIRST CVSS](https://www.first.org/cvss/v4.0/specification-document) | 4.0 | Вектор и тяжесть. Приоритет исправления обосновывается отдельно |

## Данные и модели

- [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) дополняет SSDF практиками разработки генеративных и базовых моделей.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) помогает связать риски, методы оценки и решения о выпуске.
- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) охватывает интеграцию модели в продукт. Для главы 11 полезны полномочия инструментов, цепочка поставки и ограничения ресурсов.
- [OWASP Machine Learning Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/) помечен проектом как черновик. Используй для расширения списка вопросов и отдельно подтверждай требования.
- [PyTorch Serialization](https://docs.pytorch.org/docs/stable/notes/serialization) привязан к версии библиотеки. Переключай документацию на установленную версию перед проверкой настроек.

## Как ссылаться на результаты

Пример строки — «ASVS 5.0.0 V8.2.2 · проверка границы команды · `Access.test_separate_teams` · проверена только локальная функция». Строка связывает требование, реализацию, наблюдение и ограничение. Она не подтверждает соответствие приложения всему стандарту.

## Происхождение маршрута

За основу структуры взят [Security Engineer Roadmap 2026](https://github.com/AqibTayyab/Security-Engineer-Roadmap-2026) Muhammad Aqib Tayyab. Сверенный исходный README имел Git blob `685d795ed975a0875ee35b059ecc8ae658bb353f`. [Исходная лицензия MIT](LICENSE.upstream) сохранена с указанием автора. Новые расписание, учебные сценарии, код, упражнения и критерии сдачи относятся к этой переработке. Ссылки на документацию принадлежат соответствующим проектам.

## Системное углубление · первоисточники

Проверка официальных страниц 30 декабря 2026 года; фиксируй версию документации и инструментов при выполнении опыта. Не копируй чужие учебные материалы в репозиторий; сохраняй ссылки и собственные результаты.

| Документация | Как применять |
|---|---|
| [Intel® 64 and IA-32 SDM](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html) | Том 1 — модель исполнения; том 2 — отдельные инструкции; том 3 — память и защита |
| [Microsoft x64 calling convention](https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention) · [x86-64 psABI](https://gitlab.com/x86-psABIs/x86-64-ABI) | Сравнить ABI на одинаковой собственной функции |
| [PE/COFF](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) · [ELF specifications](https://refspecs.linuxfoundation.org/elf/index.html) | Структура файла, машинная архитектура, заголовки, пределы учебного читателя |
| [LLVM](https://llvm.org/docs/GettingStarted.html) · [llvm-objdump](https://llvm.org/docs/CommandGuide/llvm-objdump.html) · [GDB](https://sourceware.org/gdb/) · [WinDbg](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/) · [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Отладить, разобрать и сверить исключительно своё приложение |
| [Linux proc](https://docs.kernel.org/filesystems/proc.html) · [Windows virtual address space](https://learn.microsoft.com/en-us/windows/win32/memory/virtual-address-space) · [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) | Границы наблюдения процессов, виртуальная память и артефакты |
| [CUDA Best Practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) | Раздельно измерить корректность, transfer, kernel и end-to-end; не переносить CPU-выводы на GPU |
| [YARA](https://yara.readthedocs.io/en/stable/) · [Sigma](https://sigmahq.io/sigma-specification/) · [ATT&CK version history](https://attack.mitre.org/resources/versions/) | Защитные правила, источник и точная версия, оценка ошибок |
| [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) (2006) · [NIST SP 800-61 Rev.3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Методика обращения с доказательствами и современный IR; не юридическая консультация |
| [CFReDS](https://cfreds.nist.gov/) · [Autopsy](https://www.autopsy.com/download/) · [Sleuth Kit](https://www.sleuthkit.org/) | Только специально проверенные безопасные образы; свой FAT12 по лаборатории G |
| [Volatility 3](https://volatility3.readthedocs.io/en/stable/) · [symbol tables](https://volatility3.readthedocs.io/en/stable/symbol-tables.html) · [macOS support note](https://volatility3.readthedocs.io/en/stable/getting-started-mac-tutorial.html) | Совместимость снимка и символов; macOS анализ не активно поддерживается |
| [Wireshark](https://www.wireshark.org/learn.html) · [официальный DNS reference](https://www.wireshark.org/docs/dfref/d/dns.html) | Пассивный офлайн-анализ искусственного PCAP |

Условия платформ: [TryHackMe Free/Premium/Max](https://tryhackme.com/pricing), [CyberDefenders Free/Pro/Business](https://help.cyberdefenders.org/en/articles/19105904-free-pro-or-business-which-cyberrange-plan-should-i-choose), [BTLO Getting Started](https://support.blueteamlabs.online/hc/en-gb/articles/27488518976412-Getting-Started-with-BTLO). Платные опции не обязательны. Использовать только безопасные учебные материалы без неизвестных исполняемых файлов. [Актуальные границы практики и ссылки на законодательство Украины](guide/constitution-ua.md#wifi) сохраняются.


## Дополнительные профессиональные ветки (30 декабря 2026)

| Источник | Использование |
|---|---|
| [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | ROE, планирование и отчётность; исторический стандарт методологии, не руководство по эксплуатации |
| [OWASP WSTG](https://owasp.org/projects/web-security-testing-guide) · [MITRE ATT&CK](https://attack.mitre.org/) | Категории контроля и защитная интерпретация наблюдений |
| [Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer) · [Wireshark User Guide](https://www.wireshark.org/docs/wsug_html_chunked/) · [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) | Симуляция, анализ своего учебного PCAP, Zero Trust |
| [PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) · [capa](https://github.com/mandiant/capa) · [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) | Разбор исключительно своих benign-программ |
| [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) · [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) · [SLSA v1.2](https://slsa.dev/spec/v1.2/) · [SPDX](https://spdx.dev/) · [Sigstore](https://docs.sigstore.dev/) · [Trivy](https://aquasecurity.github.io/trivy/) | Безопасный SDLC, CI, происхождение, состав, review |
| [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [AWS VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html) · [Azure security](https://learn.microsoft.com/en-us/azure/security/fundamentals/) · [Kubernetes](https://kubernetes.io/docs/concepts/security/) · [Terraform](https://developer.hashicorp.com/terraform/language) | Концепции облака, IAM, сети и review конфигураций |

Учебные модели не гарантируют семантику конкретного продукта; проверяй документацию нужной версии. [УК Украины](https://data.rada.gov.ua/ogd/zak/perv/text/d82054.htm) и [правовые границы курса](guide/constitution-ua.md#wifi) сохраняются.

## Доказательства для практикумов I и L

- [Сборка MSVC](https://learn.microsoft.com/en-us/cpp/build/building-on-the-command-line) и [Python subprocess](https://docs.python.org/3/library/subprocess.html) — повторяемые запуски собственной программы, код завершения и вывод. Для сопоставления с внешним расследованием используй текст [CERT-UA № 4213](https://cert.gov.ua/article/37829) без вложений.
- [CloudFormation · PublicAccessBlockConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3-bucket-publicaccessblockconfiguration.html), [get-public-access-block](https://docs.aws.amazon.com/cli/latest/reference/s3api/get-public-access-block.html) и [get-bucket-policy-status](https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-policy-status.html) — названия полей локальных примеров. [Ограничения проверки по одному бакету](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) нужны для интерпретации.
