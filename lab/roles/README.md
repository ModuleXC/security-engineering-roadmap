# H–L · Практические профессиональные кейсы

[Ветки](../../guide/specializations/roles/README.md) · [E–G](../advanced/README.md) · [Кейс-отчёт](../../templates/case.md)

Все имена, события, адреса и роли вымышлены. Данные в [cases.json](cases.json) — искусственные, не записи чужих систем. IP из документационных диапазонов, не цели для подключения. Не выполняй сетевые действия вне Packet Tracer; не используй реальные ключи, неизвестные бинарники или облачный аккаунт. Сохраняй ответы в игнорируемой папке local/. Сначала реши самостоятельно; эталонные результаты ниже и в тестах — для последующей сверки. Код тестов проверяет **только учебные модели**, не реальный firewall, IAM, YARA или CI.

Из корня репозитория:
```console
python -B -m unittest discover -s lab -v
```

<a id="h"></a>

## H · Red Team / Purple Team: контроль границ

[RTO01–08](../../guide/specializations/roles/red-team.md)

**Ситуация:** вымышленный сервис CaseDesk. Сотрудник создаёт карточку, модератор своей команды рассматривает, аудитор читает отчёт, CI выпускает артефакт. На схеме отметь Client → API → Queue → Worker → Store → Audit. Объём ROE: собственная офлайн-модель, fictitious account, чтение fixture, изменение только локальной копии тестов, время один учебный сеанс; всё остальное исключено. Стоп: неясный владелец, реальный адрес/секрет, данные третьих лиц, неучтённый эффект. Запиши, кто бы согласовал проверку в компании.

1. Разметь восемь запросов H (scope, причина, proceed/stop), **не выполняя их**. Опиши восемь разрешений ролей: автор читает своё, модератор читает и решает чужое в своей команде, аудитор использует отдельный отчёт, CI выпускает только артефакт; ни одна роль не получает все полномочия. Опиши revocation.
2. Используй [policy.py](../policy.py) и его тесты, добавь локальную проверку неизвестной роли, отзыва и чужой команды. Привяжи каждый тест к требованию; не ищи способ обойти проверку.
3. Разбери синтетические события before/after: episode HX1 — blocked+alert после 20s, HX2 — allowed+no alert, HX3 — missing source. После изменения HX2 — blocked+alert после 12s; HX3 всё ещё unknown. Каковы контроль, наблюдаемость, задержка, что нельзя подтвердить? Подготовь рекомендацию и повторную проверку.
4. Отчёт: scope, assets, 3 hypothesis, 3 evidence IDs, impact/confidence, remediation, retest. Executive summary без реальных данных.

<details><summary>Сверка H</summary>

Только local-model и fixture проходят ROE. Before у двух наблюдаемых эпизодов 1/2 блокировок и 1/2 алертов; after 2/2 и 2/2. HX3 вне знаменателя наблюдаемых, но отдельно учитывается как пробел: coverage 2/3 событий в обеих версиях. Не утверждать, что все угрозы обнаружены.

</details>

<a id="i"></a>

## I · Malware Analyst: дело TrainingViewer

[MA01–08](../../guide/specializations/roles/malware.md)

1. Создай два безопасных текста в local/, один содержит TRAINING_CASE_42 и REVIEW_FIXTURE, второй только TRAINING_CASE_42. Метаданные и хеш через Python; скопируй первый, измени букву в копии. Не скачивай исполняемые файлы неизвестного происхождения.
2. Собери собственный [reduce.cpp](../advanced/reduce.cpp) по [E](../advanced/README.md#e). Сверь базовый формат, размер, секции, импорты, одну функцию и граф переходов в Ghidra. Сначала запиши прогноз результата, затем сверяй с исходником и отладчиком. Для статических признаков укажи уверенность и альтернативу.
3. Сравни три описания I: FILE-A и FILE-B — копии одного текста (symbolic digest g1); FILE-C — другая программа с общим маркером (g2). Это синтетические идентификаторы, не реальные хеши. Данные о FILE-C ограничены: импорт ReadFile и строка не гарантируют вызов и намерение; журнал открытия учебного файла подтверждает только это чтение. Сгруппируй по идентичности отдельно от поведения.
4. На карточках I оцени reference labels/observations. Вычисли precision/recall, учти missing отдельно. Отметь какой источник необходим для вывода. Сравни со [своей YARA и Sigma](../advanced/README.md#f), в отдельной evaluation не меняй правило после просмотра результата.
5. Подготовь analyst report: chain of custody, статические и динамические факты, 2 альтернативные гипотезы, IOC с контекстом, ограничение сенсора, severity/confidence, решение о дополнительных данных.

<details><summary>Сверка I</summary>

A/B одинаковые по условию, C не то же содержимое. Маркер не доказывает родство. На шести наблюдаемых labels TP=2, FP=1, FN=1, TN=2, ещё один unknown. Precision=2/3, recall=2/3; coverage=6/7. Нельзя превращать unknown в TN; это качество учебного правила, не malware detection rate.

</details>

<a id="j"></a>

## J · Network: четыре зоны и восемь проверок

[N01–10](../../guide/specializations/roles/network.md) · [R8](../stands.md#r8)

В Packet Tracer, если установлен, создай четыре логические зоны из таблицы J. Только виртуальные устройства: Staff 192.0.2.0/26, Guest 192.0.2.64/26, Service 192.0.2.128/26, Management 192.0.2.192/26; gateway — первый пригодный адрес каждого префикса. Станции получают второй пригодный адрес. Серверы и маршрутизатор в симуляции. Никаких реальных соединений. Если нет Packet Tracer, бумажная матрица и офлайн PCAP достаточны для первого прохождения, но не для демонстрации конфигурации симулятора.

1. Рассчитай первые/последние usable, broadcast. Создай VLAN 10/20/30/40 и routing в модели. Раздели логический VLAN и IP subnet.
2. Политика для новых соединений: Staff → Service TCP443, Guest → Service DNS UDP53, Management → Service TCP443; остальное deny. Ответы разрешённого stateful соединения допускаются только в его контексте, а не как отдельное широкое правило. Если имитатор не поддерживает нужную stateful модель, явно отметь ограничение и используй stateless учебную матрицу новых соединений.
3. До проверки выпиши ожидаемый ответ по каждому J-flow; обычные разрешённые/отклонённые соединения выполняй только в симуляции. Если ACL не удалось настроить, отметь not verified, не заполняй наблюдение вымышленным результатом. Используй Simulation и счётчики симулятора.
4. Офлайн открой [queue-demo.pcap](../queue-demo.pcap) по [инструкции](../README.md#dns). NXDOMAIN — ответ DNS, не отказ firewall; задержка и отсутствие ответа требуют отдельных фактов. Сравни с тремя карточками J: DNS, policy deny, missing collector.
5. Составь матрицу доступности 8 проверок, change review, rollback и troubleshooting runbook. Для management plane предусмотрены отдельный доступ, журналы, backup конфигурации. Не используй сканирование и захват чужого трафика.

<details><summary>Сверка J</summary>

Все четыре /26 по 64 адреса, 62 usable. Broadcast .63/.127/.191/.255. Разрешены J1/J3/J5, остальные пять запрещены. Это ожидаемая политика, не результат реальной проверки. Если приложение не работает при маршрутизации, проверяй отдельно DNS, TCP и приложение.

</details>

<a id="k"></a>

## K · DevSecOps: безопасный выпуск без облака

[DS01–10](../../guide/specializations/roles/devsecops.md)

**Контекст:** toy calculus/reduce, одна одобренная зависимость dep-a v1.0, версия проекта 1.2. Воображаемый advisory для dep-a до 1.1; не настоящий CVE. До проверки выясни версию, используется ли компонент, решение owner. В учебной таблице CI роли: contributor read source, reviewer approve, builder read source/write artifact, release approver approve release, runtime read approved artifact. Не выдавай каждому write-all. У фиктивного контейнера указаны root, floating tag, unnecessary write permissions; подготовь review без запуска образа.

1. Запиши diagram и SBOM (component, exact version, license, source). Для реального SBOM нужна фактическая лицензия; учебному компоненту поставь fictional. Сверь advisory и выбери план обновления с regression test, не автоматически блокировать каждый advisory без контекста.
2. Составь локальный manifest: версия, digest SHA-256 собственного файла, исходный commit, build flags, test result, approved. Модель допуска K фиксирует только 4 строгих boolean: tests, digest_matches, reviewed, source_approved. Все должны быть true; отсутствующие, строки, числа и false запрещают выпуск.
3. Напиши отдельный Python unittest для шести K-cases, запусти. Эталонный тест репозитория проверяет условия модели; не маскирует анализ реального CI. Добавь свой случай отсутствующей проверки или ошибочного типа.
4. Создай текстовый лог со строкой TRAINING_NOT_A_SECRET и negative fixture без неё; определи, что попадание маркера в log вызывает stop. Не используй реальные токены. Запиши план отзыва/ротации только на бумаге.
5. Simulated release: после выката ошибка 1% → 8%, заданный владельцем stop threshold 5%, предыдущая версия проверена. Решение остановить дальнейший выпуск, проверить совместимость, начать согласованный rollback, проверить восстановление до baseline. Запиши evidence и English brief. Не разворачивай реальный workflow или инфраструктуру.

<details><summary>Сверка K</summary>

Разрешён только K1, K2–K6 отклоняются. Проверка хеша не подтверждает авторство. Рост 8% выше 5%, но rollback требует учёта совместимости и данных. Иначе остановись на плане восстановления.

</details>

<a id="l"></a>

## L · Cloud: IAM и конфигурация ML-сервиса

[CL01–08](../../guide/specializations/roles/cloud.md)

Декларативная учебная модель, не семантика AWS/Azure. Four principals: viewer, worker, release, auditor. Actions и resources точны; неизвестные запрещены; запрет имеет приоритет. Viewer read report; worker read model and write result; release publish model; auditor read log. Запрет worker publish model сохраняется, даже если ошибочный allow добавлен. В реальных облаках политика, inheritance, conditions, boundaries и evaluation имеют собственную семантику.

1. Восемь L-requests разметь по policy. Не создавай облачный проект. Придумай девятый штатный запрос и требование на ограничение. Сравни с официальными IAM рекомендациями.
2. Архитектура: публичный ingress (HTTPS), private workers, storage model (private), results (private), separate log sink и management plane. Матрица J служит основой, но замени DNS/Service на необходимые направления; не открывай всё ради работы.
3. Desired: storage private, encryption yes, logs yes, restore_verified yes, worker_permissions scoped. Observed в L: public, encryption yes, logs missing, restore unverified, worker broad. Зафиксируй четыре отличия; missing — отсутствие подтверждения, не доказанное отключение. Для каждого владелец, severity, confidence и corrective test.
4. Контейнерное описание: namespace ml, service account worker, runAsNonRoot false, privileged true, широкое право на все ресурсы API, отсутствует network policy. Проведи ревью защиты, предложи минимальные права, private connectivity, image provenance и отсутствие лишних secrets. Только документ, без kubectl/apply.
5. Лог L: t0 release publishes model; t1 worker reads model; t2 storage policy changed; t3 collector missing. Укажи, что событие изменения не доказывает фактическое чтение посторонним. Запланируй сохранение метаданных и authorized containment/restore. Подготовь архитектурное решение с тремя tradeoffs.

<details><summary>Сверка L</summary>

Разрешены L1/L3/L4/L6/L7, отклонены L2/L5/L8. Drift в public setting, logs, restore, permissions; encryption совпадает. Missing logs и restore unverified требуют доказательств. Закрытая сеть не заменяет разрешения на storage.

</details>
