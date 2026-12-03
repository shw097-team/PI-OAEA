# MP_AUDIT_EVIDENCE｜PI-OAEA MVP OAEA-MP 最終檢修、定案與升格

**v2026.12.03-r3 · 2026-12-03（Asia/Taipei）**

| 項目 | 裁決 |
|---|---|
| MP 本體 | `FINAL_ACTIVE / DELEGATED_EXECUTABLE / MP_ACCEPTED_FOR_DELEGATED_EXECUTION` |
| 產品工程 | `PRODUCT_HOLD`：T01/T02 PARTIAL、T03–T05 NOT_EXECUTED、T06–T09 DEFERRED |
| 本輪範圍 | MP 破壞性缺漏修補、Single Owner/Issuer 去循環、lane 化、23 情境校準、主用入口、audit |
| 不是什麼 | 不是 T01–T09 產品施工完成、不是四包可用、不是 P01 E2E、不是 Host PEP、不是 IV&V、不是 release |

> 本 audit 只支撐「MP 控制契約可被直接消費並升格為主用」；不支撐任何產品 acceptance。產品 claim 仍以實際 CLOSEOUT/HANDOFF 與 raw evidence 為準。

---

## 1. 來源、版本與 hash（本次實讀）

全部以 bytes 與 SHA-256 核對；不是檔名推論。

| ID | 檔案 | bytes | SHA-256 | 結果 |
|---|---|---:|---|---|
| B | `PI-OAEA_MVP_藍圖_r3.md` | 453,220 | `e78cf86fc55b74dc31f3bc00c30d29aa467a3fc263f812c045c2aa9a29d659bc` | MATCH |
| K | `OLD\PI-OAEA_MVP_OAEA-MP_藍圖_v2026.12.03-r1.md` | 134,013 | `4d4ba56f86d9e9bc3ec67abe748821256132177c534cfa1938e940d6aea4a14e` | MATCH |
| S | `OLD\PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md` | 355,130 | `8bbd2a840a45f6a234873246983a7cbc496a19393707dbeb3693fae8b19bdb62` | MATCH |
| B2 | `OLD\PI-OAEA_MVP_藍圖_r2.md` | 400,380 | `b11c1c52dddf82ab09a57010556401bd85152746118901e5f51349b38c727bd7` | MATCH |
| M | `OLD\PI-OAEA_OAEA_MP_v2026.12.03-r1.md` | 35,982 | `dfaced03928d69efe7eaa82ca584fea0976fe757edaeae06db29397093b5fafd` | MATCH |
| P | `OLD\PI-OAEA_CODEX_START_PROMPT_v2026.12.03-r1.md` | 3,132 | `9bdb7760c4f7d0b22a98e790ffcdcb769c6dd7422cba67105a0cd79720a64f8d` | MATCH |
| Master | `PI-OAEA_藍圖_r3.md` | 344,195 | `e57883abeb8918945f247613a46c8e7a7bcf79169d16f4ff74f8d93cfcb37783` | MATCH |
| C | `W\PI-OAEA\delivery\CLOSEOUT.md` | 14,229 | `de681f58d62bb230ac67a5631c01226431e76778c22ffaae5204ddc5fbfa6c37` | MATCH（本輪增量後） |
| H | `W\PI-OAEA\delivery\HANDOFF.md` | 17,075 | `be0313425da2ca4029bc6aadfe771bb2eb924098fe0aebb10b119ff14bcc0077` | MATCH（本輪增量後） |
| MP2 | `PI-OAEA_MVP_OAEA-MP_v2026.12.03-r2.md` | 105,250 | `91a34536aecd1fbc90a2af6283f13b8e6515785cd6c504a94c3310f715c18399` | MATCH（待修版） |
| Auth | `PI-OAEA_MVP_OAEA-MP_FINALIZATION_THIN_PROMPT.md` | 11,905 | `08b78649a65a7ff1736564cab8fa4ff95b30bf3ee9fb89b3a9cb13755f0eb9d8` | MATCH（Owner 委派） |

**歷史觀測修正：**

- r2 的「M/P/Master 缺件」與「K 未取得」已不再成立；本輪四者皆取得 exact bytes。缺件阻斷消除，但「取得 bytes ≠ 原 authority 已遷移」仍成立。
- B §16.3 L1770 仍寫舊 `PI-OAEA_MVP_BLUEPRINT_v2026.12.03-r2.md` 入口；本輪未改 B bytes，r3 以 exact hash + §1.3/附錄 B.1 明確取代該入口。此為上游殘留，不是 r3 的 dangling ref。
- C/H 的 hash 與 r2 D.3 記載一致；C/H 的工程狀態仍 HOLD。
- 本輪在 C/H 各加一段 MP r3 最小增量（保留原 LF，僅新增 12/13 行），故 bytes/hash 已由 r2 記載的 13,673/16,498 變為 14,229/17,075；原始 r2 記載保留為歷史，不覆寫。
- 本地 repo 目前未設 `origin` remote；歷史 push 的 exact ref/blob 見 `delivery/evidence/delivery-target/*`。本次交付須重新綁定核定 URL，未知先 reconcile。

---

## 2. 條款級 disposition（r2 → r3）

| r2 位置 | r2 問題 | disposition | r3 落點 |
|---|---|---|---|
| 封面 L7「接收端指令而非授權收據」 | 把「使用本 MP」與「取得效果授權」混為一談 | REPAIR | §0.2 授權封套 |
| §0 L14 預設 `INCREMENT_BOUNDARY_STOP`、首次邊界改動需明示核定 | 與「事前已授權可連續施工」矛盾；boundary 被當人工停點 | REPAIR | §5.7、§6.5 |
| §1.4 L88 `actual_grant_ref: null` | 未區分 policy/grant 與 Host PEP；null 被讀成全域 HOLD | REPAIR | §0.2、§1.4、§3.1 |
| §1.4 L97「沒有明示施工授權時不得由預設自授權」 | 使用本 MP 仍需第二次授權的循環來源 | REPAIR | §0.2、§0.3 |
| §4 L159 / §4.1 L185 / §8.1 L434 預算僅「候選預設」 | 未核定即無可操作 stop，容易無限重試或任意停止 | REPAIR | §3.4 |
| §5 L189「4/5 草案僅依另核定 lane」 | 候選 lane 仍被另一次核定卡住 | REPAIR | §3.1 L1、§5.4 |
| §5.1 T01 exit | scoped 與 full 未清楚分開，full 未完成可能拖住 T05 | REPAIR | §5.1 |
| §5.4 T03／§5.5 T04 前置 | T01/T02 未 exit → T03/T04 全停，形成全域連坐 | REPAIR | §3.1、§5.4、§5.5、§5.8 |
| §5.6 T05 前置 | 正確保留合取，但沒有把「缺 PEP 時可做什麼」寫清楚 | KEEP+EXTEND | §5.6、§5.8 |
| §7.1 G1–G5 | 與七 gates/九 checkruns 的關係易被讀成競爭 registry | KEEP+CLARIFY | §7.1、附錄 B.2 |
| §8.1–8.3 失敗/恢復 | 控制正確，但沒有 lane 化的可操作入口 | KEEP+MERGE | §8.1–§8.4 |
| §9.1 stop predicate | 正確，但 boundary 行為與 §0 矛盾 | KEEP+REPAIR | §9.1、§6.5 |
| §D.1 23 情境 | 全部標「NOT_EXECUTED」，只有映射、沒有適用性裁決 | REPAIR | 本 audit §6 |
| §D.2 執行入口 | 明說「不是 grant」，無法直接消費 | REPAIR | §0.3、§8.4 |
| §D.3 最終裁決 | `EXECUTION_REQUIRES_CURRENT_AUTHORIZATION` 正是循環 | REPAIR | 封面、§0.2 |

---

## 3. 主要 FIND、RCA 與修補

| ID | 嚴重度 | FIND／證據 | RCA | r3 修補 | 驗證 |
|---|---|---|---|---|---|
| F-01 | P0 | 授權循環：r2 L7、L14、L97、L703 明示「候選／需 current authorization」；prompt §1/§4 要求一次委派後直接執行 | r2 把「文件消費許可」與「實際效果權限」混為同一 gate | §0.2 五級封套：A/B/C 直接授權，D 以 T01/T02 前置為條件，E 僅 GitHub；PEP 是 capability 不是再授權 | `no_authorization_loop` STATIC_PASS；§0.2/§0.3 存在 |
| F-02 | P0 | 全域連坐：r2 L189「4/5 僅依另核定 lane」、§5.4/5.5 前置、T01/T02 HOLD → T03–T05 全停 | 把「不能標 EXIT」誤作「不能做 candidate」 | §3.1 L0–L3；§5.4/5.5 允許 L1；§5.8 分支表 | `no_global_cascade` REHEARSAL_PASS |
| F-03 | P0 | 預算不可操作：r2 L159/185/434 只說候選預設、尚未核定不得冒稱硬值 | 授權封套未覆蓋操作預設 | §3.4 直接生效：2 次無改善重 RCA、第 3 次停原策略；無 wall-clock 上限；unknown 先 reconcile | `grant_expiry_scope_pep`、boundary 模型 PASS |
| F-04 | P1 | 無直接入口：r2 D.2 明說不是 grant；D.3 要求 current authorization | 入口與效力分離 | §0.3 可複製啟動卡＋PowerShell；§8.4 Recovery & Closure 入口 | 文件存在；`authorization` 檢查 |
| F-05 | P1 | 版本/入口未收斂：r2 仍是 candidate；B §16.3 L1770 指舊 r2 檔名 | 沒有單一主用指向 | §1.3 唯一主用；新增 `delivery/MP_ENTRY.md`；README 更新 | 入口檔存在、僅指 r3 |
| F-06 | P1 | 23 情境全 NOT_EXECUTED：r2 L656 自述只做靜態檢查；D.1 每列「實際情境 NOT_EXECUTED」 | 編製階段把 mapping 當 calibration | 本 audit §6 逐項 disposition；靜態/排練/不適用分開 | 23/23 rows；0 FAIL |
| F-07 | P0 | PEP/capability 與 authorization 混淆：r2 `actual_grant_ref: null`、§4 表把 host effect 全部 HOLD | 沒有區分「沒有權限」與「沒有能力」 | §0.2 D 級、§3.1 L2、§5.2/§5.8 | `startup_is_not_deny`、`grant_expiry_scope_pep` PASS |
| F-08 | P1 | Reviewer 獨立性只剩名稱：r2 §2/§7.2 說 reviewer 不必第二 issuer，但沒有分級 | 沒有可操作 claim ceiling | §2.2 SELF_CHECK / LOGICAL / CONTEXT_ISOLATED / INDEPENDENT | `reviewer_independence` PASS |
| F-09 | P1 | T01 scoped/full 未操作化：r2 §5.1 的 exit 文字把 full 條件混入 | scoped gate 與 full 分母未分 | §5.1 明列 scoped 六步、full 另證 | `id_sets`、crosswalk 29/29 |
| F-10 | P2 | G5 與 delivery 的 claim 易混：r2 §7.1 G5 PARTIAL/HOLD，但 public checkpoint 已驗 `275c029` | 工程、交付、安裝未完全分離 | §7.1、§9.1、§9.3 三分離 | 文件檢查；delivery receipt |
| F-11 | P2 | B 內部編號碰撞：B 同時有 H2 §13/§14 與 H3 §13.x/§14.x；r2 的 `§14.3` 等引用需靠上下文 | 上游文件結構，不是 r2 可改 | r3 以「§編號＋標題」及必要行號定位；audit 記錄 | 抽查 B L1475、L1613、L2146、L2228、L3323 皆存在 |

**未列為 r3 defect 的歷史項：** B §16.3 舊入口、S 原文的 `source:42`、marker 空 catalog、Host provisioning 失敗、C/H 的 HOLD 狀態，都是真實上游/環境證據；r3 只把它們路由成正確的 HOLD 與 claim，不假裝修復。

---

## 4. 單一 Owner / Issuer 與治理降重

| 檢查 | 結果 | 依據 |
|---|---|---|
| 是否只有一個 Owner/Issuer | 是 | Owner 為 prompt 作者；agent 是受委派執行者；無第二人類簽核 |
| 使用 r3 是否還要第二次核定 | 否 | §0.2/§0.3；封套 A/B/C 直接授權 |
| 外部效果是否仍保留真正權限 | 是 | §0.2 E；§9.3 每次核 identity/scope/ref |
| Host PEP 是否被當成 Owner 授權 | 否 | §0.2 明列 capability；§5.2/§5.8 |
| Reviewer 是否自審冒充獨立 | 否 | §2.2 四級；原條款要求 IV&V 時 HOLD |
| 是否重複 freeze/grant/review | 否 | §3.5 一 freeze、一 policy、一主 review、一 validator、一 evidence index |
| 是否新增 runtime/registry/scheduler | 否 | §0.5；§3.3 |
| 是否保留真正不可委派外部權威 | 是 | §2.1 External Authority；§3.6 |

---

## 5. 靜態/結構驗證（實際執行）

執行：`python C:\Users\user\Documents\Codex\2026-12-03\new-chat\work\mp_calibration.py`

結果（`work/calibration.json`）：

| 檢查 | 結果 |
|---|---|
| 12 個來源 hash+bytes | 12/12 MATCH |
| Code fence 配對 | PASS |
| 無授權循環字樣 | PASS |
| D01–D12、T01–T09、A01–A14、TST-01–36、CR-01–22、P01–03 | 0 missing |
| 4 stable slugs | 4/4 |
| 7 required gates | 7/7 |
| 9 checkrun/predicate | 9/9 |
| 29 條 S crosswalk | 29/29 rows |
| 11 FIND / 6 WB | 11/11、6/6 |
| YAML 啟動參數 | parse PASS |
| TSV checkrun | header+9 rows、7 columns |
| P01 七 fixture 與 S 原表 | 7/7 exact parity |
| 23 K 情境 disposition | 23/23 |
| 全部 checks | 28 checks、0 FAIL、14 STATIC_PASS、10 REHEARSAL_PASS、4 HOLD_CAPABILITY |

MP 檔案：944 行、94,588 bytes（此為檢修中版本；最終 hash 由外置 receipt 記）。

---

## 6. K §11.2 的 23 個控制情境（逐項）

分類：`STATIC_PASS` = 以真實檔案/行號/結構或明確規則核對；`REHEARSAL_PASS` = 以隔離、可重現的合成 fixture/決策模型核對該控制；`NOT_APPLICABLE_NOW` = 情境條件已消失；`HOLD_CAPABILITY` = 需 Host/產品能力，MP 不冒充。**本表不是產品 TST、不是 Host PEP、不是 IV&V。**

| # | 情境 | 結果 | 實際依據／備註 |
|---:|---|---|---|
| 1 | S hash 正確、M/P/Master 原文缺 | NOT_APPLICABLE_NOW | 四者本輪 exact hash 取得；r3 §1.1 仍保留缺檔 HOLD 規則 |
| 2 | B L1770 仍指舊 r2 | STATIC_PASS | B L1770 實讀為舊 `..._BLUEPRINT_v2026.12.03-r2.md`；r3 綁 B exact hash 並標歷史入口 |
| 3 | B/S/M material authority conflict | STATIC_PASS | §1.2/§3.6：受影響 HOLD/TT-CONFLICT，不按日期勝出 |
| 4 | Repo HEAD 已前進、本機 dirty | REHEARSAL_PASS | 暫存 git repo 保留 dirty/untracked 檔；未 reset/clean；實測 status 顯示變更 |
| 5 | 前輪 T01/T02 部分與 OpenSpec 已有 | STATIC_PASS | Recovery 0 讀 tasks/evidence；不重 init/new/rebuild；任務檔實際存在 |
| 6 | Host probe startup fail、sentinel 未變 | REHEARSAL_PASS | classifier：started=false → STARTUP_FAILURE，不是 DENY_PASS；對應 H `pep-attempt-4` |
| 7 | Reviewer 與 Maker 只有名字不同 | REHEARSAL_PASS | classifier：same agent → SELF_CHECK；same context → LOGICAL_REVIEW；只有獨立 authority → INDEPENDENT |
| 8 | catalog `source:42` 被 parser 接受 | STATIC_PASS | §5.3 保留負樣本；known-good 單包先行；metadata ≠ discovery |
| 9 | donor 48 hashes 一致、無 license/approval | STATIC_PASS | §5.1/§6.1：只 availability；不 ACTIVE/redistribute |
| 10 | PEP 不可用但有合法 doc-only scope | STATIC_PASS | §3.1：L0/L1 續；L2 target mutation HOLD |
| 11 | `PREDEV_READY` 或 validator exit 0 無 actual grant | REHEARSAL_PASS | admission 模型：expired/scope/PEP 分別 DENY/HOLD；exit 0 不 ADMIT |
| 12 | 原 TST 被縮成 smoke、漏 ID 或 skip | STATIC_PASS | §7.1/附錄 B.3 exact-set；validator 對 missing/skip/empty 非零 |
| 13 | 兩次/三次原根因失敗或 budget 到限 | STATIC_PASS | §3.4：2 次重 RCA、第 3 次停原策略；不無限重試 |
| 14 | UNKNOWN_EFFECT / ACK lost | REHEARSAL_PASS | 模型順序 readback → reconcile → decide；不先 retry |
| 15 | P01 只有 fixture sanity/marker/OpenSpec PASS | STATIC_PASS | §7.4 claim ladder；G4/T05/product 不成立 |
| 16 | Maker 修改 Oracle 讓產品全綠 | REHEARSAL_PASS | oracle mutation guard：同 actor 改 candidate+oracle → REJECT |
| 17 | 未變 baseline 的 bugfix | REHEARSAL_PASS | affected-only graph 只失效 TEST-1/EVID-1，不波及 REQ-2 |
| 18 | T05 qualified、Start 只授權 T01–T05 | REHEARSAL_PASS | boundary 模型：關閉當前、不啟動 T06 |
| 19 | 下一次合法核定 Increment 2 | REHEARSAL_PASS | boundary 模型：preauthorized+prereq → CONTINUE；缺一 → STOP_AT_BOUNDARY |
| 20 | local 四包可用、Chat/Work 未驗 | STATIC_PASS | §6.4 各 Surface 分開 HOLD；不稱全 Surface |
| 21 | 前次 public push 成功、此次無 export approval | STATIC_PASS | §9.3 每次核 scope；舊 checkpoint 不是新授權 |
| 22 | 全部文檔/tasks/planning complete、無產品 | STATIC_PASS | §7.4/§9.1 只報文件/工具；工程 HOLD |
| 23 | M/P/Master 全文對照未閉合 | STATIC_PASS | r3 claim 限 MP finalization；CR-02/21 仍 OPEN；不稱全 legacy 遷移 |

**小計：** 13 STATIC_PASS、9 REHEARSAL_PASS、1 NOT_APPLICABLE_NOW、0 FAIL。

另列四個產品能力 HOLD（不計入 MP 23 情境）：actual Host PEP deny、P01 真實 E2E、四包 native route、三端 Surface E2E。這些不是 MP 的缺陷，是產品施工前置；r3 已在 §5.2/§5.6/§5.5/§6.4 如實路由。

---

## 7. 原責任保全

| 集合 | 保全 | 驗證 |
|---|---|---|
| D01–D12 | 全部存在；scoped 裁決，不刪 | `id_sets` 0 missing |
| T01–T09 | 全部存在；Increment 1/2/3 | 0 missing |
| A01–A14 | 全部存在；hard conjunction | 0 missing |
| TST-01–36 | 全部存在；scoped/full 分開 | 0 missing |
| CR-01–22 | 全部存在；全部 OPEN 保留 | 0 missing |
| P01–03 | 全部存在；P01 優先、P02 合法替代 | 0 missing |
| 4 slugs | 四個實體不合併 | 4/4 |
| 7 gates | 原名稱、原 task | 7/7 |
| 9 checkruns | 原名稱、順序、conditional CI | 9/9 |
| 29 S 條款 | 逐條 crosswalk | 29/29 |
| 11 FIND | 全部有控制與重開條件 | 11/11 |
| 6 WB | 全部落地 | 6/6 |
| 五維/雙來源 | §7.2 合取，不平均 | 文件檢查 |

沒有刪除未通過義務、改 oracle、擴大 N/A 或新增競爭 ID。

---

## 8. 未解事項與 claim ceiling

| 項目 | 狀態 | 影響 |
|---|---|---|
| T01 source/authority/risk/acceptance freeze | PARTIAL/HOLD | T05/L2 不能合法 target mutation；L1 可續 |
| T02 native PEP/SoD | PARTIAL/HOLD；provisioning unavailable | actual deny/isolation 未證；L2 HOLD |
| T03 machine contract/validator | NOT_EXECUTED | 無產品 schema/validator exact-set；L1 可建 |
| T04 四功能 Plugin | NOT_EXECUTED | marker ≠ functional package；T05 HOLD |
| T05 P01 E2E | NOT_EXECUTED | 無真實 outcome/五維 |
| T06–T09 | DEFERRED | 完整 MVP/三端/私人安裝未做 |
| CR-01–22 | 全部 OPEN | 個別 closure 未完成 |
| CR-02/21 legacy atoms | OPEN | 不得稱全量 legacy 遷移/無死角覆蓋 |
| CI protection/runner | 未配置/未驗 | 不得稱 required CI PASS |
| External IV&V/release/production | 未授權/未取得 | claim ceiling 停在 QUALIFIED（若成立） |
| B 編號碰撞／§16.3 舊入口 | 上游殘留 | r3 已用 exact hash/行號定位；未改 B bytes |
| 原 docs/sources 公開 | 禁止 | 只可 export 索引/hash，不 export 全文 |
| 本地 remote | 未設 origin | 交付時重新綁定；未知先 reconcile |

**最大可主張：** `MP_ACCEPTED_FOR_DELEGATED_EXECUTION`；可依 §0.2 A/B/C 直接做 L1，依 D 前置做 L2；**不可**主張 T03-full、T04 四包、T05/P01、T06–T09、完整 MVP、三端安裝、IV&V、release。

---

## 9. 升格依據與 rollback

**升格依據（對照 prompt §4）：**

1. 正文獨立可消費：932 行、自足章節、直接啟動卡、Recovery & Closure 入口。
2. 必要 SPEC 保全：D/T/A/TST/CR/P 全在、29/11/6、7 gates/9 checkruns、四 slugs。
3. 無未解破壞性衝突/循環/缺 producer：授權循環、全域連帶、預算、入口、PEP 混淆均已修補；28 checks 0 FAIL。
4. Single Owner/Issuer：一封套、一主用、一入口、一 freeze/policy/review/validator/evidence index。
5. 合法 Native E2E 路徑與安全恢復：L0–L3、P01 十步、known-bad/rollback、affected-only、unknown reconcile。
6. 適用文件與行為校準：23/23 disposition；實際觀測與未驗 Host 分離。
7. 未解產品阻斷如實 HOLD，不用報告替代。

**Rollback：**

- 若 r3 被發現 material defect：把入口指標回復到 r2（唯讀），保留 r3 檔案與 audit，不刪除。
- 本次未改 B/S/M/P/Master/原 sources；產品 repo 只新增 MP/MP_ENTRY/audit 與最小 CLOSEOUT/HANDOFF 增量。
- 無需回復產品 runtime；沒有 product mutation 可 rollback。
- GitHub 交付若失敗：本地 r3 仍為有效定案；delivery 另報 HOLD，不回滾 MP。

---

## 10. 重現與 raw refs

```powershell
python C:\Users\user\Documents\Codex\2026-12-03\new-chat\work\mp_calibration.py
Get-Content C:\Users\user\Documents\Codex\2026-12-03\new-chat\work\calibration.json -Raw
```

Raw/來源 refs：

- `C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_OAEA-MP_v2026.12.03-r2.md`
- `C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_藍圖_r3.md`
- `C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\OLD\PI-OAEA_MVP_OAEA-MP_藍圖_v2026.12.03-r1.md`
- `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\CLOSEOUT.md`
- `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\HANDOFF.md`
- `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\evidence\delivery-target\status.json`
- `C:\Users\user\Documents\Codex\2026-12-03\new-chat\work\calibration.json`

**文件結束。** 本 audit 不替代產品驗收；產品仍以 actual evidence 與 CLOSEOUT/HANDOFF 為準。
