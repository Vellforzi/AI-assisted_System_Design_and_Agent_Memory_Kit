# New-context goal: implement the GPT-5.6 / GPT-6 harness improvements

Status: Ready-to-use owner kickoff prompt; not yet dispatched
Last aligned: 2026-09-07
Audience: owner and a fresh Codex implementation context
Runtime impact: none until the owner submits the prompt below
Authority: proposed execution scope for owner submission; the implementation plan records acceptance criteria

Copy the prompt below into a new context opened for the Kit repository.
The linked plan is the durable handoff; the old conversation is not required.

```text
Создай цель и выполни улучшение harness Agent Memory Kit для GPT-5.6 и GPT-6
по сохранённому плану:
C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit/docs/plans/harness_gpt56_gpt6_implementation_plan.md

Репозиторий:
C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit

Моя рабочая ветка и база этой задачи — new_version. Не используй main как
базу. Из main можно выборочно перенести подходящие изменения после проверки
совместимости с v5; полное слияние веток не требуется.

Цель: привести инструкции, профили внедрения, автономность, восстановление
после compaction и бюджет контекста к согласованному поведению; добавить
опциональные актуальные рекомендации для моделей и проверяемые сценарии.
Сохранить grounding, реальные границы полномочий и лёгкий Core без Project Map.

Разрешаю необходимые локальные изменения Kit: документы, инструкции,
шаблоны, соответствующие helpers, тесты, eval-сценарии и минимальную навигацию.
Выполни этапы H1–H6 до проверяемого инженерного результата, а не только
составь ещё один план. Не запрашивай повторное разрешение на уже заданный
scope, обычные локальные решения и необходимые проверки.

Сначала прочитай план и действующие инструкции, проверь branch/HEAD и
незакоммиченные изменения. План основан на new_version 6e6ccbd; более новые
изменения не откатывай. Если текущий checkout занят, используй изолированный
worktree от new_version. Не затирай чужую работу.

Для read-only пилотов доступны:
C:/Alex/Self/projects/workspace-memory-gis
C:/Alex/Self/projects/ai-stock-analyst

В этих проектах только исследуй релевантные инструкции, навигацию и размеры
контекста. Подготовь предложения внедрения в Kit, но не меняй проектные
файлы, память или продуктовый код. GIS customer source находится отдельно:
C:/Alex/Magnus/projects/gis2.0-front — изменения там в эту цель не входят.

Не добавляй API runtime, vector DB, фоновые процессы или обязательные для
Core инструменты. Не меняй глобальные настройки Codex. Не выполняй commit,
push, merge, deploy, публикацию или установку интеграций. Не обращайся к
секретам, счетам и broker/runtime состоянию.

Сохрани различия между transient session state, checkpoint и принятой
долговременной памятью. Compaction сам по себе не отменяет активную задачу
и её scope. Новые сообщения с уточнениями корректируют текущую работу;
вопрос о статусе не заменяет цель.

Проверки должны доказывать нужное поведение и соответствовать риску.
Отдельно учитывай структурные тесты, записанные traces и реальные прогоны
моделей. Используй доступную разрешённую среду для model evals, если она
есть; не создавай ради них платную API-инфраструктуру или отдельные
пользовательские задачи. При отсутствии такой среды заверши инженерную
часть и протокол evals, явно запиши model comparison: not_run. Не выдавай
fixtures за реальные прогоны и не обещай измеренную экономию без измерений.

Цель считается выполненной, когда изменения Kit готовы к review,
применимые проверки проходят, существенные дефекты устранены, подготовлены
два проекта внедрения для read-only пилотов и честный отчёт о model evals.
Эмпирическая валидация моделей и применение изменений в проектах — отдельные
статусы; не называй их выполненными без фактических результатов.

В финале дай краткий отчёт по-русски: что изменено, что проверено,
какие ограничения остались и где лежат результаты. Артефакты Kit пиши
на английском в существующем стиле. У этой цели нет заданного token budget.
```

Related: [implementation plan](harness_gpt56_gpt6_implementation_plan.md).
