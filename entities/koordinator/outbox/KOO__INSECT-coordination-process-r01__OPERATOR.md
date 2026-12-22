# Проект «НАСЕКОМОЕ» — координация исследовательско-конструкторской работы r0.1

status:
COORDINATION_PROCESS_PREPARED

entity:
KOO / КООРДИНАТОР

project_time:
omitted

## 1. Человеческий смысл

ОПЕРАТОР поручил организовать коллективную исследовательско-конструкторскую работу над проектом «НАСЕКОМОЕ», не подменяя работу специалистов работой одного универсального исполнителя и не выбирая конструкцию заранее.

Задача этого документа — установить минимальный рабочий процесс: кто и когда подключается, как передаётся проверяемый контекст между ChatGPT Classic и Codex, где сохраняются результаты, как сравниваются инженерные варианты и какой первый профильный шаг следует выполнить.

Документ не утверждает окончательную конструкцию, число конечностей, кинематику, привод, материал, электронную архитектуру или способ автономной навигации.

## 2. Проверенная входная граница

Repository:
puev5691/wellbeing-hq

Fresh pre-write main:
504efcbb23b23ae470d9042641e21bc76a9470e6

Authoritative KOO writer:
entities/koordinator/current/KOO__replacement-current-writer-r14.md

Writer blob:
71de935a2c33403a0071d83a16f08cf85d9b4795

Writer status:
WRITER_ESTABLISHED / KOO r1.4

Active Project Sources:
R07

R07 activation blob:
0751a00489dd8f3f4ac5feeda900a22ade1b3f99

Verified active source identities:
- Project Core v2.5: a42f7dca6a7469a54fa2da24aae0da4e549c9d33
- Entity Roles v2.4: 1772339cb74dae8550bfbd2e33401c34a929e911
- File Work Canon v2.4: e9c29d62057f34e4f771d6057a36d9b7f72e74c2
- Source Loading Policy v2.2: 69eb657f260a019f76e8e707c880ea88c1dfa0bf
- Recovery Canon v1.6: 233117e1c9509d730e1f5ec532b1cabe3f786609
- Task Conveyor Canon v1.2: df7896d867eeeffff506319538fedad938856686

Task Conveyor v1.3:
NOT_ACTIVE

Repository search before publication:
no existing artifact containing project name «НАСЕКОМОЕ» was found.

Exact current OPERATOR authority:
the current chat instruction directs KOO to organize this project, save one verifiable coordination document, and prepare the first substantive profile task. This exact instruction does not release unrelated queues, does not authorize automatic activation, and does not broadly cancel existing SECE priority controls.

The standing SECE decision PAUSE_NEW_NON_CRITICAL_PROFILE_TASK_ISSUANCE=YES remains in force generally. This document treats the present project action only as a separately explicit OPERATOR-authorized exception for preparing one bounded first profile task. No broader pause release is inferred.

## 3. Исходная инженерная постановка

Purpose:
autonomous wheel-legged household mechanoid for assisting a person with cargo movement.

Confirmed initial parameters:
- nominal payload: 20 kg;
- maximum payload: 30 kg;
- operation on strongly uneven terrain;
- characteristic passages: 50–100 cm, narrowest passages are not mandatory;
- follow a person;
- autonomously deliver cargo to a designated place;
- wait for unloading;
- up to eight wheel-equipped limbs;
- preferred body idea: round or hexagonal platform with radial limbs;
- exact kinematics: NOT_SELECTED;
- multi-platform articulated composition: prospective idea, NOT_REQUIRED_FOR_FIRST_PROTOTYPE;
- 3D printing may be used for mechanism studies and scale prototypes.

Priority technical references named by OPERATOR:
- ROS 2 joint_trajectory_controller:
  https://control.ros.org/humble/doc/ros2_controllers/joint_trajectory_controller/doc/userdoc.html
- ODrive control modes:
  https://docs.odriverobotics.com/v/latest/manual/control.html#control-modes

These references are inputs for later control/actuator work. Their existence does not force ROS 2, ODrive, BLDC servo joints, or any particular kinematics.

## 4. Специализации и порядок подключения

### 4.1 Existing approved project roles

**ОПЕРАТОР**
Defines need, practical constraints, accepts or rejects engineering decisions, authorizes profile work when required.

**КООРДИНАТОР**
Keeps project priorities and dependencies, selects the next authorized step, reconciles specialist results, detects conflicts and returns decision gates to OPERATOR. KOO does not design the mechanism instead of specialists.

**КОНСУЛЬТАНТ**
Appropriate for the first stage: clarify the engineering problem, expose missing inputs, compare option classes and consequences without pretending that a final design has been selected.

**КОДЕР**
Connect only when a defined model, algorithm, simulator, control prototype or code-level verification task exists. Code is not used to decide mechanical assumptions that specialists have not defined.

**СИСАДМИН**
Connect when computing hardware, communications, local network, onboard compute, storage, deployment environment or infrastructure integration becomes a real task.

**РЕДАКТОР**
Connect after factual engineering material exists and needs a readable description, publication, instruction or presentation. RED must not turn candidate conclusions into approved facts.

**КАНЦЕЛЯР**
Connect only when terminology, responsibility boundaries, external obligations, safety wording, policy or a short formal rule actually needs clarification. KAN is not a routine secretary for every engineering note.

**АРХИВАРИУС**
Connect at meaningful preservation/recovery checkpoints, when project state, key experiment results or an important decision lineage needs durable recoverability. ARH is not inserted into every ordinary task.

**ШТАБИСТ**
Connect when the collaboration process itself needs review: repeated handoff failures, stale-state, unclear lifecycle, conflicts between workflows, or a need to revise the organizational mechanism. SHT does not choose the robot design.

### 4.2 Needed engineering specializations that are not yet approved Entity roles

The active Entity Roles v2.4 does NOT define dedicated roles named:
- КОНСТРУКТОР / механик-конструктор;
- ЭЛЕКТРОНЩИК / специалист по приводам и силовой электронике;
- специалист по автономной навигации/робототехнике.

Therefore this document does not silently create such Entities or infer their standing authority.

They are recorded as **project specialization needs**. If recurring independent work proves they are necessary, KOO should return an explicit role/instance proposal to OPERATOR. Until then, bounded exploratory work must be assigned only through an existing role whose approved scope actually covers the step, or through a separately explicit OPERATOR instruction for a one-off specialist context.

## 5. Минимальный рабочий цикл

The project uses the following causal cycle:

1. **Question is selected.**
   KOO chooses one engineering uncertainty that blocks useful progress and has exact authority.

2. **One profile specialist receives one bounded task.**
   The task contains confirmed inputs, unknowns, prohibited assumptions, expected result and stop conditions.

3. **Specialist returns a verifiable result.**
   Calculations, source tables, code, CAD, test data or a reasoned comparison are saved as files/artifacts. Chat discussion alone is not the durable result.

4. **Independent challenge where useful.**
   A different relevant specialist may review assumptions or failure modes. The second result does not overwrite the first.

5. **KOO reconciles.**
   KOO identifies agreement, contradiction, missing evidence and exact decision points. "Last write wins" is not used.

6. **OPERATOR decision when choice is actually required.**
   Candidate engineering alternatives remain candidates until the decision boundary is reached.

7. **Next step.**
   Only the next authorized profile task is activated.

Parallel work is permitted only for independent questions with separate authority and no shared-writer or causal conflict.

## 6. Общее информационное поле

The common durable field is the existing GitHub information field, not hidden memory of either ChatGPT Classic or Codex.

For the initial stage, do not create a separate document tree merely for appearance. Provenance remains with the Entity that produced each result, using exact immutable locators.

This coordination document acts as the first root locator of the project.

When project artifacts begin to accumulate, KOO may introduce a minimal project index that points to:
- current confirmed requirements;
- active engineering questions;
- specialist results;
- decisions and their evidence;
- physical/digital prototype artifacts;
- unresolved contradictions.

Do not copy the same substantive result into multiple "current" documents.

### Environment boundary

**ChatGPT Classic**
Best used for sustained dialogue with OPERATOR, problem interpretation, specialist discussion, comparison of alternatives, review and decision preparation.

**Codex**
Use for bounded repository/file/code/model execution: calculations, scripts, simulations, CAD-generation code, tests, structured comparisons and reproducible artifacts.

A Codex session is not automatically KOO or another current-writer Entity. It receives only the task authority and write scope explicitly provided for that attempt.

Context transfer between environments is through exact task text plus verifiable external artifacts/locators. Hidden model memory is never the required transport.

## 7. Как фиксировать инженерную аргументацию

For each meaningful engineering result, preserve only what is needed to reproduce the conclusion:

- exact question;
- confirmed inputs and ranges;
- assumptions explicitly marked as assumptions;
- alternatives compared;
- method/calculation/test;
- result;
- observed limitations/failure modes;
- source locators when external claims matter;
- what decision the result supports, if any.

A failed calculation or prototype is preserved when it eliminates a plausible path or reveals a reusable lesson.

Do not create a separate report, manifest, receipt card and summary for the same ordinary result unless the route or integrity requirement actually needs them.

## 8. Передача результатов между специалистами

Normal sequence:

specialist result
→ immutable locator/version
→ next specialist receives exact locator in its task
→ next specialist verifies the referenced version before relying on it.

Publication alone is not delivery.
Delivery alone is not receipt.
Receipt is not substantive acceptance.

KOO records acceptance only when the receiving/deciding side actually accepts that exact result for the stated purpose.

OPERATOR should not manually copy referenced files when the receiving Entity can retrieve them by locator. OPERATOR manually transfers the prepared task PROMPT into the target Entity chat unless an exact approved automation authority exists.

## 9. Первый содержательный профильный шаг

### Why this step comes first

The project currently has many attractive mechanical ideas but no agreed mechanical problem frame. Selecting six/eight limbs, 2/3 joints, wheel steering, actuator technology or ROS control before defining the comparison space would turn preferences into hidden requirements.

The first useful step is therefore an **option-space and requirement-gap analysis**, not a design.

Existing approved role suitable for this step:
КОНСУЛЬТАНТ.

### Prepared activation payload

**АДРЕСАТ: КОНСУЛЬТАНТ**

Resume-First if continuity of your current instance is proven. If your applicable recovery/current-writer boundary cannot be verified, stop and return the exact blocker instead of reconstructing state.

**Проект:** «НАСЕКОМОЕ».

**Authority:** this task becomes active only when OPERATOR manually sends this exact payload to the КОНСУЛЬТАНТ chat. KOO preparation/publication alone does not activate it.

**Goal:** build the engineering comparison space for the first mobile platform without choosing the final construction.

**Confirmed inputs:**
- payload 20 kg nominal, 30 kg maximum;
- strongly uneven household terrain;
- normal available width approximately 50–100 cm; narrowest passages need not be traversed;
- follow a person;
- autonomously deliver cargo and wait for unloading;
- up to eight wheel-equipped limbs;
- OPERATOR prefers a round or hexagonal platform with radial limbs, but this is a preference, not a fixed design;
- multi-platform articulated composition is a future direction only;
- 3D printing can be used for mechanism studies and scale prototypes.

**Task:**
1. Decompose the mobility problem into terrain/obstacle capabilities that materially affect kinematics.
2. Identify 4–7 genuinely different kinematic architecture classes worth comparing. Do not restrict the set to "six wheel-legs" merely because it was discussed earlier.
3. For each class, state what it can and cannot do, likely complexity, actuator count/order of magnitude, controllability, static stability, failure behavior and suitability for 3D-printed scale experiments.
4. Identify the minimum missing OPERATOR measurements or observations that would eliminate major alternatives.
5. Define comparison criteria for the next mechanical specialist/modeling task.
6. Separate confirmed requirements, OPERATOR preferences, engineering assumptions and speculative future ideas.
7. Do not select a winner unless one alternative is already impossible from confirmed inputs; if so, explain the exact contradiction.

**Priority references for awareness only:**
- ROS 2 joint trajectory controller:
  https://control.ros.org/humble/doc/ros2_controllers/joint_trajectory_controller/doc/userdoc.html
- ODrive control modes:
  https://docs.odriverobotics.com/v/latest/manual/control.html#control-modes

These references do not imply required use of ROS 2 or ODrive.

**Allowed actions:**
- read-only research using public technical sources;
- engineering reasoning and rough order-of-magnitude estimates explicitly marked as estimates;
- creation of one result file with source links.

**Not authorized:**
- final design approval;
- creation of new approved Entity roles or canons;
- procurement;
- hardware actuation;
- production changes;
- autonomous activation of another specialist;
- treating assumptions as OPERATOR requirements.

**Terminal result:**
one file containing the option-space comparison, missing-input list, recommended next specialist question, and exact source locators for material external claims.

**Return:**
return the exact immutable locator/version of the result to KOO / ОПЕРАТОР.

**Stop after result.**
Do not launch the next specialist automatically.

## 10. Expected later specialist sequence

This is a planning order, not an automatic queue:

1. CONSULTANT: option space and requirement gaps.
2. Mechanical specialization: one-leg / suspension / platform geometry candidates and physical constraints.
3. Drive/electronics specialization: actuator/gear/encoder/controller feasibility against mechanical loads.
4. KOD: parameterized simulation/model/code only after mechanical variables and comparison cases are defined.
5. Cross-review: mechanics vs drive/control feasibility.
6. OPERATOR decision on first scale prototype.
7. 3D-printed physical experiment.
8. Only after mobility mechanics are credible: onboard compute, perception, follow-me and autonomous delivery.

No step after item 1 is activated by this document.

## 11. Result and delivery state

Saved result:
this coordination document.

Prepared:
first profile task for КОНСУЛЬТАНТ.

Automatically activated:
NO.

Delivered to КОНСУЛЬТАНТ:
NO.

Receipt by КОНСУЛЬТАНТ:
NO.

Substantive acceptance by КОНСУЛЬТАНТ:
NO.

Project source/canon mutation:
NONE.

New approved Entity role:
NONE.

Final robot design:
NOT_SELECTED.

## 12. Next operator action

Manually send the prepared activation payload from section 9 to the existing КОНСУЛЬТАНТ chat.

After the CONSULTANT terminal result returns, KOO must fresh-reconcile it before preparing any mechanical modeling or Codex task.
