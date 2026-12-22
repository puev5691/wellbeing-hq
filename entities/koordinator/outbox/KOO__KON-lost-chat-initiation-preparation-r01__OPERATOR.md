# KOO → OPERATOR: КОНСУЛЬТАНТ — восстановление операционной линии и подготовка новой инициации r0.1

status: KON_OPERATIONAL_LINE_RECONCILED__NEW_INSTANCE_INITIATION_PREPARED
entity: KOO / КООРДИНАТОР
target_entity: KON / КОНСУЛЬТАНТ
project_time: omitted

## Человеческий смысл

КОНСУЛЬТАНТ как логическая Сущность не отменён: он остаётся в ENTITY-MAP и в действующем approved role source v2.4.

Однако его долговременное состояние не было доведено до нормального recovery/current-writer контура. В текущем HQ:
- entities/konsultant/current не содержит self-state/current-writer;
- outbox, handoff и receipts не содержат рабочих результатов;
- inbox содержит инфраструктурные уведомления;
- отдельный внешний recovery locator/version для KON не подтверждён.

Поэтому новый чат нельзя объявлять продолжением старого экземпляра и нельзя реконструировать его прежнее self-state по памяти.

## Проверенная причинная линия

### 1. Сущность зарегистрирована

ENTITY-MAP:
puev5691/wellbeing-hq@9905df6389c85ec476678e2637edc8642d6bb093:ENTITY-MAP.md
current blob:
2df669fa8d24b95fbac1ce340b8253fc40ebb78f

Запись:
КОНСУЛЬТАНТ → entities/konsultant/

### 2. Действующая роль

Active Project Source R07:
entity-roles-short-v2_4-approved.md
blob:
1772339cb74dae8550bfbd2e33401c34a929e911

Роль:
КОНСУЛЬТАНТ помогает разбирать постановку задачи, недостающие вводные, варианты решений и последствия. Не подменяет профильную Сущность там, где уже требуется исполнение.

### 3. Recovery уже был неизвестен

KOO recovery registry:
puev5691/wellbeing-entity-bootstrap@f2b01d4e88ecff16c0102759e19b075e0a4088fb:
entities/koo/boards/KOO__entity-recovery-registry__KOO.md
blob:
82c25fb10f17cc975e7af523927abfab1e98ec09

KON:
locator/version не подтверждены
state:
unknown

KOO snapshot:
puev5691/wellbeing-entity-bootstrap@f2b01d4e88ecff16c0102759e19b075e0a4088fb:
entities/koo/recovery/2026-09-05/KOO__snapshot__KOO.md
blob:
5c39b7fb60cbae3e460bb40c7a1908a5eaf43414

Preserved instruction:
KON — не поднимать автоматически.

Это не означает отмену роли. Это означает отсутствие основания автоматически восстанавливать прежний экземпляр.

### 4. Последний найденный адресный контакт

KOO notification:
puev5691/wellbeing-hq@df3d74a95835ba456e908564eb0bb9f98b1532c0:
entities/konsultant/inbox/KOO__shd-staff-role-update__KON.md
blob:
e2ced5855814586466264d172b3213c0b48b3ba6

Activation boundary:
puev5691/wellbeing-hq@6742980c62ee82d120aff11b426c8c2fd3c97249:
routes/activation/KOO__shd-staff-role-update__KON.activation.md
blob:
2714671ca8892891390a97d20f584cac0b3ea99e

Recorded state:
detector_status: PASS
activation_requested: yes
processing_started: no
activation_status: activation_failed
failure_reason: exact_entity_chat_resume_not_supported_by_current_adapter
operator_manual_ping_required: yes

После этого в current/outbox/handoff/receipts KON не найдено нового профильного результата.

## Вывод о том, куда исчез КОНСУЛЬТАНТ

Информационное поле не доказывает удаление или уничтожение старого ChatGPT-чата.

Проверяемо установлено другое:
- recovery KON уже был unknown;
- автоматическое возобновление старого чата было запрещено/не предусмотрено;
- 12 сентября попытка адресной активации не смогла возобновить конкретный Entity-chat;
- требовался ручной ping ОПЕРАТОРА;
- подтверждённого processing_started после этого нет;
- более позднего current-writer/recovery/result KON не найдено.

Следовательно operational line KON фактически оборвалась на границе ручного возобновления старого чата. Точная судьба UI-чата остаётся UNKNOWN и не реконструируется.

## Граница новой инициации

Новый чат следует считать NEW KON instance.

Resume-First не применяется, потому что continuity прежнего экземпляра не доказана.

Поскольку внешний recovery KON не подтверждён, новый экземпляр не должен заявлять восстановление старого self-state.

Допустимая цель первого запуска:
- проверить активные Project Sources;
- восстановить только утверждённую роль и её границы;
- проверить отсутствие более свежего KON current-writer/recovery;
- явно зафиксировать historical self-state = UNKNOWN / NOT_INHERITED;
- вернуться к ОПЕРАТОРУ с initiation result;
- не выполнять профильную задачу «НАСЕКОМОЕ» в этом же шаге;
- не устанавливать current-writer без отдельного Writer Gate.

## Подготовленный PROMPT для нового чата

АДРЕСАТ: KON / КОНСУЛЬТАНТ

INITIATION-REQUIRED. Это новый экземпляр. Не заявляй Resume-First и не считай себя продолжением утраченного старого чата.

ОПЕРАТОР разрешает выполнить только bounded Initiation Gate нового экземпляра КОНСУЛЬТАНТА.

Сначала fresh-check:
1. puev5691/wellbeing-hq main;
2. active Project Sources R07;
3. ENTITY-MAP;
4. entities/konsultant/current, inbox, outbox, handoff, receipts;
5. наличие более нового current-writer, initiation result, recovery locator или superseding decision для KON.

Обязательный role source:
puev5691/wellbeing-hq:
entities/koordinator/outbox/source-set-r03-approved/entity-roles-short-v2_4-approved.md
expected Git blob:
1772339cb74dae8550bfbd2e33401c34a929e911

Роль КОНСУЛЬТАНТА:
помогать разбирать постановку задачи, недостающие вводные, варианты решений и последствия; не подменять профильную Сущность там, где уже требуется исполнение.

Historical evidence:
- KOO recovery registry:
  puev5691/wellbeing-entity-bootstrap@f2b01d4e88ecff16c0102759e19b075e0a4088fb:
  entities/koo/boards/KOO__entity-recovery-registry__KOO.md
  blob 82c25fb10f17cc975e7af523927abfab1e98ec09
  KON = unknown.
- KOO snapshot:
  puev5691/wellbeing-entity-bootstrap@f2b01d4e88ecff16c0102759e19b075e0a4088fb:
  entities/koo/recovery/2026-09-05/KOO__snapshot__KOO.md
  blob 5c39b7fb60cbae3e460bb40c7a1908a5eaf43414
  preserved boundary: KON — не поднимать автоматически.
- Last found KON activation:
  puev5691/wellbeing-hq@6742980c62ee82d120aff11b426c8c2fd3c97249:
  routes/activation/KOO__shd-staff-role-update__KON.activation.md
  blob 2714671ca8892891390a97d20f584cac0b3ea99e
  activation_failed because exact_entity_chat_resume_not_supported_by_current_adapter;
  processing_started=no; operator_manual_ping_required=yes.

Initiation rules:
- do not reconstruct hidden/unwritten historical self-state;
- do not infer old current-writer;
- do not replay historical inbox/tasks;
- do not execute the project «НАСЕКОМОЕ» task during this initiation;
- do not create current-writer authority;
- do not mutate foreign current-state;
- do not change Project Sources/canons;
- do not treat memory as project state.

Return one initiation result with:
- exact fresh HQ HEAD;
- exact active source identities checked;
- current KON repository state;
- whether any newer writer/recovery/supersession was found;
- restored role and boundaries;
- historical self-state = UNKNOWN / NOT_INHERITED unless exact evidence proves otherwise;
- initiation outcome;
- exact blocker if full initiation cannot be verified;
- one next allowed step.

Expected safe terminal when no conflicting newer evidence is found:
NEW_KON_INSTANCE_ROLE_LOADED__HISTORICAL_STATE_NOT_INHERITED__WAITING_OPERATOR_WRITER_OR_TASK_DECISION

STOP after initiation result. Do not begin «НАСЕКОМОЕ».

## Pre-write boundary

HQ main before this result:
462fe43122e0026cb186925cf7093ac9741a1656

KOO current-writer:
entities/koordinator/current/KOO__replacement-current-writer-r14.md
blob:
71de935a2c33403a0071d83a16f08cf85d9b4795
status:
WRITER_ESTABLISHED

No KON current-writer or external recovery was found in the reviewed current HQ/bootstrap evidence.

terminal:
PASS_KOO_KON_OPERATIONAL_LINE_RECONCILED_AND_NEW_INITIATION_PROMPT_PREPARED
