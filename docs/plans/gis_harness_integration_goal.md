# GIS harness integration goal

Status: ready for owner submission; not dispatched
Last aligned: 2026-09-07
Audience: owner and a fresh GIS external-memory context
Runtime impact: none until the owner submits the prompt
Authority: proposed execution scope; the linked plan defines acceptance

## Goal

Prepare a verified selective GIS external-memory adoption of the Kit harness
improvements, retaining authority boundaries and critical checks, with a smaller
continuation read set and a tested customer-adapter transfer package.
Customer adapter activation, publication, and empirical model readiness are
separate outcomes.

## Owner kickoff prompt

Open a context for C:/Alex/Self/projects/workspace-memory-gis and submit:

```text
Создай цель и выполни этапы G1–G6 интеграции улучшений harness Agent Memory Kit
во внешнюю память GIS по плану:
C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit/docs/plans/gis_harness_integration_plan.md

Целевой репозиторий:
C:/Alex/Self/projects/workspace-memory-gis
Настроенная ветка внешней памяти — main. Это не main репозитория Kit.

Источник улучшений — незакоммиченный worktree:
C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit-harness
Его база — Kit new_version, 6e6ccbde76d329cfc275ee33bacb7e428cc02be3.
Одного этого commit недостаточно: улучшения находятся в рабочих файлах.
Проверь fingerprint из:
C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit/docs/plans/gis_harness_source_snapshot.json
При различиях изучи изменения и зафиксируй фактически принятый источник.
Не заменяй его Kit main и не откатывай более новую работу.

Цель: согласовать инструкции и их зеркала, локальную автономность в
разрешённом scope, восстановление после compaction, steering и бюджет
контекста; сохранить selective Standard, специализированные карты,
внешнюю память и критические проверки GIS. Подготовить и проверить
избирательный пакет переноса адаптера на временной копии.

Разрешаю необходимые локальные изменения в projects/gis2-front/:
agent/AGENTS.md, релевантных agent/codex/**, workspace/AGENTS.md,
workspace/.codex/** и workspace/docs/** — только в пределах G1–G6.
Это включает явно названные политики Project Map, навигацию, smoke/drift
проверки, manifests, минимальные export/install helpers и отчёт внедрения.
Не копируй весь Kit и не меняй несвязанные файлы этих каталогов.

Сначала прочитай действующие инструкции, bootstrap и project.json,
проверь branch/HEAD, незакоммиченные изменения и реальные пути/ссылки.
Соблюдай pre-write sync внешней памяти: при необходимости разрешаю fetch
и fast-forward-only её настроенной main, только при чистом совместимом
дереве. При divergence не делай reset или merge-коммит; останови
зависимое применение. Если checkout занят или изменения затронут живой
адаптер через ссылки, используй изолированный worktree от проверенной
ветки внешней памяти. Сохрани чужую работу и резервные копии своих целей.

Учти выявленные расхождения: project.json и agent-kit manifest указывают
разные старые источники Kit; canonical agent и workspace-копии отличаются;
--preserve-config в текущем installer защищает group=config, тогда как
bootstrap помечен local-config. Не устраняй расхождения слепым копированием.
Сохрани историю происхождения и запиши fingerprint нового selective overlay.

Customer repository:
C:/Alex/Magnus/projects/gis2.0-front
В этой цели никаких записей туда, включая ignored AGENTS/.codex/docs.
Для существующих drift-проверок допустимы только необходимые read-only
чтения. Не обновляй customer dev, не запускай product audit и не меняй
продуктовый код. Продуктовая база GIS остаётся dev.

Не меняй operations/runs, audit baselines, weekly-audit runtime, расписания,
внешние задачи, src/**, package/dependency файлы, секреты или глобальные
настройки Codex. Не устанавливай интеграции, не создавай API runtime,
фоновые процессы или платную инфраструктуру. Не выполняй commit, push,
merge-коммит, deploy или публикацию.

Сохрани приоритет владельца и customer/analyst требований, secondary-роль
Project Map и emergency-only working_state. Не создавай внутренний backlog,
автоматические handoff или записи памяти для обычных задач. Текущая цель
разрешает только явно перечисленные изменения governance; это не
постоянное разрешение на будущие memory updates.

Явный запрос на локальное исправление разрешает необходимые изменения
и проверки в своём scope без повторного согласования. Compaction не
отменяет цель или полномочия. Уточнения корректируют активную задачу,
вопрос о статусе не заменяет её. Не повторяй действия с действительными
receipts; при нехватке существенных доказательств останови зависимый шаг.

Сокращай контекст без потери действующих ограничений и незавершённых
обязательств. Выполни strict coverage и независимые budget checks.
Сохрани contract-first, red-green evidence, independent challenge и
критические regression gates; verify:full для продуктовой работы
не отменяй. Не запускай продуктовые suites ради правки навигации.

Проверь selective package на временном адаптере: точный список изменений,
сохранность bootstrap/local-config и посторонних файлов, повторную
установку без новых изменений и восстановление из backup.
Полный installer на customer workspace не запускай.

Разделяй структурные проверки, synthetic traces и реальные model evals.
При отсутствии совместимой разрешённой среды укажи model comparison:
not_run; не обновляй ради этого CLI и не называй fixtures прогонами.
Не обещай измеренную экономию без измерений.

Заверши инженерную интеграцию до reviewable результата, исправь
существенные дефекты и подготовь точный handoff для будущей активации
customer adapter. Повторного разрешения на этот локальный scope и
обычные проверки не запрашивай.

В финале кратко по-русски: изменения, проверки, budget before/after,
ограничения и расположение результата. Отдельно укажи готовность внешней
памяти, customer_adapter_activation: not_applied, статус model evals и
отсутствие публикации. Полное внедрение в customer workspace не заявляй.
Артефакты пиши в существующем стиле и языке проекта.
У цели нет заданного token budget.
```

Related: [integration plan](gis_harness_integration_plan.md) and
[source fingerprint](gis_harness_source_snapshot.json).
