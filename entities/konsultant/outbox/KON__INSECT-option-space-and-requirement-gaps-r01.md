# КОНСУЛЬТАНТ — пространство вариантов и пробелы проекта «НАСЕКОМОЕ» r01

status: CONSULTANT_OPTION_SPACE_ANALYSIS_COMPLETE
terminal: RESULT_SAVED__STOP_BEFORE_NEXT_SPECIALIST

entity: KON / КОНСУЛЬТАНТ
instance: current initiated and Writer-Gate-approved chat
project: «НАСЕКОМОЕ»
project_time: omitted

## Основания и граница задачи

ОПЕРАТОР прямо поручил КОНСУЛЬТАНТУ определить, кого подключать к проекту сейчас и кого можно оставить на потом. Это ровно первый профильный шаг, подготовленный КООРДИНАТОРом: option-space and requirement-gap analysis. Выполняется только эта консультация. Другие Сущности не активируются.

Текущая coordination basis:
- repository: puev5691/wellbeing-hq
- main checked before result creation: 29fc908da8593e3c76e3204184199b3fc58f9bab
- source: entities/koordinator/outbox/KOO__INSECT-coordination-process-r01__OPERATOR.md
- Git blob: f2adcb3245fb6ae0d3f6f2752fd95453b8d4576c
- approved role source: Entity Roles v2.4, blob 1772339cb74dae8550bfbd2e33401c34a929e911
- active Source Set: R07; activation-result blob 0751a00489dd8f3f4ac5feeda900a22ade1b3f99
- task-conveyor v1.2 blob: df7896d867eeeffff506319538fedad938856686
- current KON writer artifact: entities/konsultant/current/KON__fresh-establishment-current-writer-r01.md at commit 29fc908da8593e3c76e3204184199b3fc58f9bab, blob 8eec707afac9bb417c2b4dd90c99d80dc01d6be4

This result does not approve a design, create an Entity role, authorize procurement, hardware actuation, production changes, or start another specialist. Estimates below are order-of-magnitude architecture comparisons, not calculated sizing.

## Confirmed starting inputs

From the current KOO coordination basis:
- nominal payload 20 kg; maximum payload 30 kg;
- strongly uneven household terrain;
- normal passage width approximately 50–100 cm; the narrowest passages need not be traversed;
- follow a person, autonomously carry cargo to a designated place, and wait for unloading;
- up to eight wheel-equipped limbs are allowed as an option;
- OPERATOR prefers a round or hexagonal body with radial limbs; this is a preference, not a fixed requirement;
- a multi-platform articulated body is a future direction, not required for the first prototype;
- 3D printing may be used for mechanism studies and scale prototypes;
- exact kinematics and final architecture remain NOT_SELECTED.

The ROS 2 trajectory-controller and ODrive references named in the KOO task are awareness-only. They do not require those products or determine mechanical architecture.

## The terrain problem that must be measured

“Strongly uneven” is not yet a design envelope. For each candidate, mobility is driven by a small set of measurable conditions:

1. **Obstacle profile:** maximum vertical step/threshold; gap or trench width; isolated rocks/debris; whether stairs are required; whether obstacles can be avoided.
2. **Surface and traction:** hard floors, rugs, thresholds, grass, gravel, mud or other deformable ground; wet/loose surfaces; floor-protection requirements.
3. **Grade:** maximum uphill/downhill slope and cross-slope, including whether the payload can shift.
4. **Envelope and maneuvering:** maximum platform width/length/height, doorway width, turning radius or in-place-turn requirement, and minimum underbody clearance.
5. **Cargo:** package size, attachment method, center-of-gravity range, whether the 20–30 kg load may move during acceleration or on slopes.
6. **Mission:** desired speed, distance per trip/charge, operating duration, indoor/outdoor split, acceptable noise, and whether the robot ever must carry cargo up stairs.

The first four can eliminate large architecture classes. Cargo placement is needed before comparing stability and joint/actuator loads. Speed and distance are needed before trading rolling efficiency against walking capability. Until these are answered, “six or eight limbs” is not a sufficient design requirement.

## Architecture classes worth comparing

| Class | Capability and limits | Complexity / actuators (rough estimate) | Stability, failure and scale prototype |
|---|---|---|---|
| **1. Conventional 4-wheel chassis, differential or steering, passive/compliant suspension** | Best baseline for floor, yard paths and modest irregularities. Low obstacle ability is constrained by wheel radius, clearance, traction and chassis high-centering; cannot be assumed to cross steps just because it is 4WD. | Low. About 2–4 wheel drives; add roughly 2 steering actuators for car-like steering. Passive suspension adds no actuator. | Simple to package, repair and print. Stable on a broad wheelbase when the center of gravity stays inside its support region. A failed drive or a wheel losing contact can stop or reduce traction depending on drivetrain. Good first benchmark/control case. |
| **2. Six-wheel rocker-bogie or related passive articulated suspension** | Passive links help maintain wheel contact and negotiate larger rocks/depressions than a rigid wheelbase, at slow speed. It is not an automatic stair climber and does not solve narrow turning, indoor floor protection or soft-ground traction. | Medium mechanical complexity, low suspension-control burden. Six drive motors; steering may add 0–4 actuators depending on layout. NASA Perseverance uses six wheel motors and four steering motors, but its lunar/planetary design is not a household sizing template. | A mature linked geometry provides a useful stability and contact benchmark. Link/joint damage or a seized wheel can compromise contact; remaining drives do not guarantee recovery. Scale-printable, but linkage friction, wheel compliance and contact loads need physical tests. |
| **3. Actively articulated 4–6 wheel platform (active suspension/body leveling, optional independent steering)** | Can adapt ride height, wheel contact and body pose while remaining primarily wheeled. Helps with unevenness within its geometric range; active suspension alone does not give the foothold choice of a stepping leg. | Medium/high. Indicatively 4–6 drive motors plus 4–6 suspension actuators; add up to 4–6 steering actuators if independently steered. Exact count depends on coupled/passive axes. | More controllable pose and contact, but more sensors, joints and failure states. A locked suspension/steering joint can reduce mobility or bind the chassis. Good for comparing whether active leveling is sufficient before adding full legs. |
| **4. Four-limb wheeled-legged hybrid** | Wheels roll efficiently on traversable ground; articulated legs reposition wheels, adjust body pose or step over obstacles. More capable across mixed surfaces, but the step/terrain performance depends on leg reach, joint placement and control. | High. Four wheel drives plus approximately 2–3 actuated leg joints per limb: about 12–16 actuated coordinates as a first estimate. The ETH ANYmal research platform used 16 actuated coordinates, including four wheel actuators; this is an existence proof, not a required count. | Can redistribute contacts and body pose; walking stability must be checked against footholds, support polygon, payload location and motion. Joint or wheel failure is not automatically fault-tolerant. Scale prototypes are useful for geometry/gait screening, but not for validating full-load strength or traction. |
| **5. Six/eight radial wheel-equipped articulated limbs** | Closest to the preferred “round/hexagonal body with radial limbs” idea. Can offer multiple contact choices and potential redundancy, but extra legs do not by themselves guarantee obstacle capability, stable turning or simple control. | Very high. Illustrative estimate: 6–8 wheel drives plus 2–3 actuated joints per limb gives roughly 18–32 actuated axes before any separately steered wheel joints. This is a configuration estimate, not a minimum. | Potentially many support contacts; the support polygon and usable footholds change with terrain and gait. More joints, wiring, collision zones and single-fault interactions; a disabled limb can leave the body unstable or obstruct others. Scale testing is valuable, but the full 20–30 kg load must be checked independently. |
| **6. Tracked base with active front/rear flippers (conditional alternative)** | Include only if measurements show stairs, large thresholds or debris are central. Tracks give continuous contact and flippers can assist step transitions; this departs from the wheel-equipped-limb preference, and it may be poor on delicate floors, tight turns, loose debris and long indoor operation. | Medium/high. Roughly 2 track drives plus 2–4 flipper axes. Flipper control and track-ground interaction add complexity. | Broad contact can help at low speed, but skid steering, slip, track jam/damage and flipper failure are important modes. A printed scale model can test geometry, but not realistic track friction or wear. |

Actuator counts exclude payload handling, sensors, computation, battery and any safety reserve. They are not motor selections or cost estimates.

### Main trade-off

The actual decision is not “wheels versus legs” in the abstract. It is whether measured household obstacles exceed what a simple wheelbase and passive suspension can cross while keeping the platform, payload and floor safe.

- If obstacles are mainly rugs, thresholds and irregular outdoor paths with no required stair climbing, start by comparing Classes 1–3. They are simpler and may satisfy the mission.
- If there are frequent high steps, gaps, changing slopes or surfaces where the robot must deliberately choose contacts, Classes 4–5 become relevant.
- If stair/debris traversal is a hard requirement, include Class 6 as a separate alternative and test floor/turning consequences.
- Do not treat six/eight wheel-legs as selected merely because they are visually preferred.

These are conditional filters, not a winner recommendation.

## Minimum OPERATOR observations before the mechanical comparison

Ask for a small measured “route card,” not a complete engineering specification:

1. A photo with a ruler of the largest required threshold/step and any gap; mark whether stairs are in scope.
2. The worst normal surface and slope (including cross-slope), and the surface types the robot must not damage.
3. The narrowest required passage and available turning space; give a maximum acceptable robot width if known.
4. Approximate cargo dimensions and where it would sit; state whether it can shift.
5. Required trip distance and a reasonable target speed, even as ranges.

If the operator does not know exact figures, a short video and approximate ruler measurements are sufficient to eliminate clearly unsuitable classes. These are missing inputs, not assumed requirements.

## Who to involve, and when

**Needed now:** no additional specialist before the measurement questions. KОНСУЛЬТАНТ has completed the first comparison task.

**Next, once the route card is available:** one mechanical specialization. Ask it to take the surviving 2–3 architecture classes and compare platform envelope, wheel/foot geometry, one-leg or suspension linkage, contact/load paths for 20 kg nominal and 30 kg maximum, clearance, turning, and a printable mechanism test. It should return no-go constraints and measurements still needed, not final design approval.

**Later, after mechanics narrows the geometry:**
- a drive/electronics specialization to check motor/gear/encoder/controller and battery feasibility against actual wheel/leg loads, speed and duty cycle;
- КОДЕР only after mechanical variables and comparison cases are defined, for a parameterized model/simulation or control prototype;
- СИСАДМИН only when onboard compute, communications, storage or deployment environment become concrete tasks;
- РЕДАКТОР after technical findings exist and need publication or user-facing documentation.

No downstream specialist is activated by this result. KOO must reconcile this exact result before preparing a mechanical task. OPERATOR should resolve the five route-card questions or explicitly accept that the mechanical comparison must use stated ranges and assumptions.

## Criteria for the next mechanical task

Compare candidates against the same scenarios:
- step height / gap / slope / cross-slope and surface;
- payload 20 kg nominal and 30 kg maximum, with center-of-gravity range;
- width, turning space and underbody clearance;
- contact continuity and static/dynamic stability as appropriate to speed;
- actuator count and failure/degraded-mode behavior;
- floor protection, noise and service access;
- printable prototype value, build complexity and what a scale test can/cannot prove.

Require the specialist to mark each input as confirmed, assumed or unknown. Do not let a scale prototype result stand in for a full-load, full-friction or safety validation.

## Source locators

Internal project inputs:
- KOO coordination basis, exact current main blob f2adcb3245fb6ae0d3f6f2752fd95453b8d4576c: https://github.com/puev5691/wellbeing-hq/blob/29fc908da8593e3c76e3204184199b3fc58f9bab/entities/koordinator/outbox/KOO__INSECT-coordination-process-r01__OPERATOR.md
- Active Source Set R07 record, blob 0751a00489dd8f3f4ac5feeda900a22ade1b3f99: https://github.com/puev5691/wellbeing-hq/blob/29fc908da8593e3c76e3204184199b3fc58f9bab/entities/koordinator/outbox/KOO__source-set-r07-activation-result__OPERATOR.md
- Entity Roles v2.4, blob 1772339cb74dae8550bfbd2e33401c34a929e911: https://github.com/puev5691/wellbeing-hq/blob/29fc908da8593e3c76e3204184199b3fc58f9bab/entities/koordinator/outbox/source-set-r03-approved/entity-roles-short-v2_4-approved.md
- Recovery Canon v1.6, blob 233117e1c9509d730e1f5ec532b1cabe3f786609: https://github.com/puev5691/wellbeing-hq/blob/29fc908da8593e3c76e3204184199b3fc58f9bab/entities/koordinator/outbox/source-set-r03-approved/entity-state-preservation-and-recovery-canon-v1_6-approved.md
- Task Conveyor v1.2, blob df7896d867eeeffff506319538fedad938856686: https://github.com/puev5691/wellbeing-hq/blob/29fc908da8593e3c76e3204184199b3fc58f9bab/entities/koordinator/outbox/task-conveyor-v1_2-approved/task-conveyor-canon-v1_2-approved.md

Primary technical references:
- NASA/JPL, Perseverance rover components and rocker-bogie/wheel/steering specifications: https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/
- Harrington & Voorhees, “The Challenges of Designing the Rocker-Bogie Suspension for the Mars Exploration Rover,” NASA NTRS conference paper: https://ntrs.nasa.gov/citations/20040084284
- Bjelonic et al., “Keep Rollin’—Whole-Body Motion Control and Planning for Wheeled Quadrupedal Robots,” ETH Zürich repository / IEEE RA-L primary paper: https://www.research-collection.ethz.ch/bitstream/20.500.11850/332134.1/1/2019_ral_bjelonic.pdf
- Saranli, Buehler & Koditschek, “RHex: A Simple and Highly Mobile Hexapod Robot,” original experimental paper, Carnegie Mellon repository: https://publications.ri.cmu.edu/storage/publications/pub_files/pub4/saranli_uluc_2001_1/saranli_uluc_2001_1.pdf
- Eto, Sato & Yamakawa, “Step-Climbing Motion Acquisition of Tracked Robot with Flippers…,” ISTVS 2024 paper record and abstract: https://2024.istvs.org/submissions/papers/5620
- Belter et al., “Integrated Motion Planning for a Hexapod Robot Walking on Rough Terrain,” IFAC World Congress primary paper; support-polygon stability check and foothold/slip planning: https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/2234.pdf

## Stop

This is the single requested consultant result. No mechanical, drive/electronics, coding, systems or editorial specialist was activated. No construction was selected, no hardware or procurement action was taken, and no design approval is implied.

KOO reconciliation and a separate OPERATOR decision remain necessary before any downstream specialist task is issued.
