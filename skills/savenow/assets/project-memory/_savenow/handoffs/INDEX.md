# 工作线交接索引

- 最近更新：{{BEIJING_TIME}}

## Active

| 工作线 ID | handoff ID | 路径 | 当前断点 | 下一道门 |
|---|---|---|---|---|
| {{WORKSTREAM_ID_OR_NONE}} | {{HANDOFF_ID_OR_NONE}} | `{{PATH_OR_NONE}}` | {{BREAKPOINT_OR_NONE}} | {{NEXT_GATE_OR_NONE}} |

## Waiting

| 工作线 ID | handoff ID | 路径 | 等待什么／谁 |
|---|---|---|---|
| {{WORKSTREAM_ID_OR_NONE}} | {{HANDOFF_ID_OR_NONE}} | `{{PATH_OR_NONE}}` | {{WAIT_CONDITION_OR_NONE}} |

## Parked

| 工作线 ID | handoff ID | 路径 | 恢复条件 |
|---|---|---|---|
| {{WORKSTREAM_ID_OR_NONE}} | {{HANDOFF_ID_OR_NONE}} | `{{PATH_OR_NONE}}` | {{RETURN_CONDITION_OR_NONE}} |

## Done / Superseded / Archived

| 工作线 ID | handoff ID | 状态 | 路径 | 完成证据或取代关系 |
|---|---|---|---|---|
| {{WORKSTREAM_ID_OR_NONE}} | {{HANDOFF_ID_OR_NONE}} | {{STATUS_OR_NONE}} | `{{PATH_OR_NONE}}` | {{PROOF_OR_REPLACEMENT_OR_NONE}} |

## Legacy mapping

| 旧文件 | 对应工作线／handoff | 当前角色 | 保留位置 |
|---|---|---|---|
| `{{LEGACY_PATH_OR_NONE}}` | {{IDS_OR_NONE}} | {{ROLE_OR_NONE}} | {{PRESERVED_LOCATION_OR_NONE}} |
