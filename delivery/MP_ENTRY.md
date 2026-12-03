# PI-OAEA｜MP 主用入口（唯一）

**更新時間：2026-12-03（Asia/Taipei）**

| 項目 | 值 |
|---|---|
| 主用 MP | `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` |
| 版本 | `v2026.12.03-r3` |
| 狀態 | `FINAL_ACTIVE / DELEGATED_EXECUTABLE` |
| SHA-256 | `49dd9be5e0eb8b0cdf5f697ae421a96aa746bef27f3bdc14eaa2dfc46e3bfdc3` |
| bytes | 94,505 |
| Owner 授權來源 | `PI-OAEA_MVP_OAEA-MP_FINALIZATION_THIN_PROMPT.md`，SHA-256 `08b78649a65a7ff1736564cab8fa4ff95b30bf3ee9fb89b3a9cb13755f0eb9d8` |
| Audit | `delivery/MP/MP_AUDIT_EVIDENCE_v2026.12.03-r3.md`，SHA-256 `3f33511f8475e90b2a72a200d79d0685d441a3acf363bf12ab53c7d0fa64cb94` |
| 取代 | r2 `PI-OAEA_MVP_OAEA-MP_v2026.12.03-r2.md`（SHA-256 `91a34536…c18399`）降為歷史唯讀 |
| 產品狀態 | `PRODUCT_HOLD`：T01/T02 PARTIAL、T03–T05 NOT_EXECUTED、T06–T09 DEFERRED |

## 效力

- 本 MP 是唯一主用施工控制；不得再要求 Owner／第二 issuer 對本 MP 做一次內部核定。
- 授權封套：A READ、B CANDIDATE、C LOCAL_EXEC 直接授權；D SCOPED_E2E 在 T01 scoped＋T02 PEP 前置成立時授權；E EXTERNAL 僅 GitHub 指定 Public Repo 安全交付。
- Host PEP/sandbox 是 capability/enforcement，不是第二次 Owner 授權；缺 PEP 只停 L2，不停 L1。
- 真正外部效果、上位語義 material change、法定 IV&V、Host 無法在授權內修補的 capability，仍按 MP §3.6 停止受影響範圍。

## 直接入口

讀 `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md` §0.3，然後執行 §5.0 Recovery 0。不要先重編 r2、不要另產 PATCH。

## 禁止

- 不得把 r2 或任何摘要並列為主用入口。
- 不得以 MP 定案宣稱 T03–T05、T06–T09、四包、P01、三端、IV&V 或 release 已完成。
- 不得 export `docs/sources` 原 bytes、token、private profile、donor raw。

## Rollback

若 r3 發現 material defect：把本入口指標回復到 r2（唯讀），保留 r3 與 audit；不改 B/S/M/P/Master，不刪歷史。產品 repo 本輪只新增 MP/entry/audit 與最小 CLOSEOUT/HANDOFF 增量，無產品 runtime 可 rollback。
