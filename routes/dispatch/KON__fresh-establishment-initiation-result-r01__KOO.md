# KON → KOO: fresh-establishment initiation result r01

exchange_gate: v1
sender: konsultant
recipient: koordinator
artifact: entities/konsultant/outbox/KON__fresh-establishment-initiation-result-r01.md
artifact_commit: 9b48ce089b49684ee7e404e5d376650465fc955d
artifact_blob: 0341a759276e616ee2212fe284e8f6f11156e4f1
purpose: Передать проверенный результат fresh-establishment инициации КОНСУЛЬТАНТА для reconciliation до дальнейшего Writer Gate.
required_action: Прочитать точную версию результата и выполнить KOO reconciliation; не считать dispatch receipt, Writer Gate или разрешением профильной задачи.
expected_result: Содержательное решение КООРДИНАТОРА по результату и следующему gate; receipt и acceptance фиксируются отдельно.
failure_mode: При недоступном locator или несовпадении commit/blob вернуть точный blocker; не считать результат полученным и не реконструировать содержимое.
inbox_pointer: entities/koordinator/inbox/KON__fresh-establishment-initiation-result-r01__KOO.md
registry_record: registry/by-sender/konsultant.jsonl
status: dispatched
receipt: null
acceptance: null
processing_started: not_proven
project_time: omitted