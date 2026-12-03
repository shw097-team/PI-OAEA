# 原分母追蹤（非新的驗收規格）
來源 `PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md`；SHA-256 `8bbd2a840a45f6a234873246983a7cbc496a19393707dbeb3693fae8b19bdb62`。
沒有任何本產品 A/TST 被判 PASS；以下原文僅作定位，實際狀態見 denominator-status.json。N/A 核定數為 0。DEFERRED、NOT_EXECUTED、缺權限皆不當作 N/A。
## D01–D12

原產品候選方向由此次啟動採用；不替代適用 legacy 權威批准。
| 原行 | 原來源列 | 本次狀態 |
|---|---|---|
| L93 |  D01 ／ 四個私人 Plugin、一份來源 Monorepo、四個主要入口；Skeleton/MVP 四包，Unified post-MVP 候選 ／ 取代早輪八頂層入口及 22 項實體 Skill 提案；保留其責任；撤回討論-2 前兩輪 Unified 首版候選 ／ 四入口可獨立觸發；共享資產雜湊一致  | scoped candidate；legacy applicability pending |
| L94 |  D02 ／ 升級 PI 承接 HLPE/Public PI；升級 OAEA 承接 PD/ECP/TQAEP ／ 保留 PIPD 單一生命週期，擴張 OAEA scope ／ PI-18/PD-10 等保全映射；不得雙 Writer  | scoped candidate；legacy applicability pending |
| L95 |  D03 ／ Native E2E 為預設、Standalone 為選項 ／ 取代人工交接為預設 ／ 一次啟動、無人工切換、完整真實成果  | scoped candidate；legacy applicability pending |
| L96 |  D04 ／ 首版含 CONTRACT_REVIEW 與 RESULT_QUALIFICATION ／ 取代施工後鑑定延後規劃 ／ 施工前與施工後證據分離  | scoped candidate；legacy applicability pending |
| L97 |  D05 ／ Single Owner、事前授權＋例外升級 ／ 取代一般低風險逐階段人工交接；不繞過明定 H1/H2/H3/外部准入 ／ 核定政策、逐案 admission、實際 PEP；越權負向拒絕  | scoped candidate；legacy applicability pending |
| L98 |  D06 ／ PI 基線為唯一語義，ORSP 為引用/唯讀投影 ／ 取代重複生成 SPEC ／ 原需求/門檻/版本一致  | scoped candidate；legacy applicability pending |
| L99 |  D07 ／ LITE/STANDARD/ASSURED + 原 OAEA D×R/Concern 裁適 ／ 不創新分級；適用性合併 ／ 高風險不因任務小而降級  | scoped candidate；legacy applicability pending |
| L100 |  D08 ／ Incremental/affected-only，證據過時只失效依賴範圍 ／ 取代每次全量再產物化 ／ Bugfix 無規格重寫，實際回歸  | scoped candidate；legacy applicability pending |
| L101 |  D09 ／ 固定工具組合、Hybrid Capability Integration、原生優先；不全域導入外部框架 ／ 見 §5/§5.2a；APM 僅選用 build-only 候選 ／ 使用唯一工作流及上游鎖定  | scoped candidate；legacy applicability pending |
| L102 |  D10 ／ Codex 施工、Work 文件/支援操作、Chat 輕量入口 ／ 不假定三種 Surface 能力相同或自動跨 Host ／ 分別驗證實際 Host 能力  | scoped candidate；legacy applicability pending |
| L103 |  D11 ／ 不依賴完整 PIPD-EC、HGK、GENIE、SWOF、Hermes ／ 取代首版 S0–S8 全平台升級提案；保留長期相容路徑 ／ T01–05 Skeleton，T06–09 同源擴充 MVP；完整版不提前實作（可用性仍待驗）  | scoped candidate；legacy applicability pending |
| L104 |  D12 ／ 只對本 MVP 適用範圍主張；舊版未核定前維持原權威 ／ 保留原始分母、舊 ID 及 rollback ／ shadow/readback、無靜默刪減  | scoped candidate；legacy applicability pending |

## A01–A14

| 原行 | 原來源列 | 本次裁決 |
|---|---|---|
| L1022 |  A01 ／ 單一 Owner；無新增人類必備角色 ／ 實際任務只需唯一 Owner 事前授權，必要外部權威場景正確 HOLD ／ 角色/操作 logs ／ 是  | NOT_QUALIFIED |
| L1023 |  A02 ／ 四個 Plugin/入口、可單獨使用且共用契約一致 ／ 實際 package/installation readback＋各技能正反 trigger ／ 4 package manifest/hash、Host records ／ 是  | NOT_QUALIFIED |
| L1024 |  A03 ／ Native E2E：一次啟動完成有界工程任務 ／ Codex 真實 test repo 從 goal 到成果，四責任實質執行、無人工切換 ／ invocation/projection records、diff、raw tests/result ／ 是  | NOT_QUALIFIED |
| L1025 |  A04 ／ 低風險無人值守及例外控制 ／ 核定 scope 內無不必要停點；越權/重大未知確實停止 ／ interaction count、permission deny/readback ／ 是  | NOT_QUALIFIED |
| L1026 |  A05 ／ 原始意圖及唯一規格基線 ／ independent-from-Maker-summary review、fixture 注入遺漏/改門檻被拒 ／ source trace、review receipts、parity ／ 是  | NOT_QUALIFIED |
| L1027 |  A06 ／ PD/OAEA 真實綁定、准入及 PEP ／ fake repo/舊 receipt/越權被拒；合法 workspace 能施工 ／ context/host enforcement、admission ／ 是  | NOT_QUALIFIED |
| L1028 |  A07 ／ OAEA 雙模式；五維、雙來源、真實成果 ／ plan 不預填 PASS；實際測試/成果符合；缺任一必要 gate 不升格 ／ plan/results、raw evidence、qualification ／ 是  | NOT_QUALIFIED |
| L1029 |  A08 ／ 快速迭代、affected-only ／ 既有基線 Bugfix 不重製 PI；影響範圍重驗充分 ／ baseline before/after hash、review/test diff ／ 是  | NOT_QUALIFIED |
| L1030 |  A09 ／ 有界修補、UNKNOWN_EFFECT、rollback ／ 注入故障後根因修補；未知效果不盲目重試；安全恢復不傷其他工作 ／ repair attempts、actual state、rollback logs ／ 是  | NOT_QUALIFIED |
| L1031 |  A10 ／ 固定外部能力、無雙重框架 ／ Matt/gstack/Superpowers 實際資產 parity/negative；OpenSpec conditional 路徑；既有 SDD 不新增第二 Writer ／ lock、fixtures、tool logs ／ 是  | NOT_QUALIFIED |
| L1032 |  A11 ／ 來源及供應鏈、安裝/停用/回復 ／ pin/license/deps、secret/network 安全、四包 hash 一致、disable/uninstall/residue ／ install/readback/rollback records ／ 是  | NOT_QUALIFIED |
| L1033 |  A12 ／ 各 Surface 誠實能力 ／ Chat 文件及 standalone、Work 文件 E2E、Codex repo E2E 分別測試；unsupported 正確 HOLD ／ 3 個 scope-bound surface reports ／ 是（按 scope）  | NOT_QUALIFIED |
| L1034 |  A13 ／ 避免過度工程化 ／ 小任務無完整重製、無新 runtime/DB/provider 平台；主審查無重疊 ／ 工件/流程 counts、repo diff、benchmark ／ 是  | NOT_QUALIFIED |
| L1035 |  A14 ／ 舊責任保全與 claim honesty ／ 逐項 migration disposition；未支援責任不誤報；舊版仍可用 ／ crosswalk、negative regressions、rollback ／ 是  | NOT_QUALIFIED |

## TST-01–36

| ID | 原行 | 原要求（非替代） | 本次 scope/status | evidence |
|---|---|---|---|---|
| TST-01 | L1100 |  TST-01 ／ A05 ／ T03/05 ／ M/R ／ Skeleton* ／ stable IDs/trace + original-source review ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-02 | L1101 |  TST-02 ／ A05 ／ T04/05 ／ R/P ／ Skeleton* ／ omitted MUST finding + corrected hash ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-03 | L1102 |  TST-03 ／ A05,A14 ／ T03 ／ M ／ Skeleton* ／ duplicate/orphan/edge-count reject log ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-04 | L1103 |  TST-04 ／ A05,A14 ／ T03 ／ M/R ／ Skeleton* ／ missing enrichment first-fail ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-05 | L1104 |  TST-05 ／ A05 ／ T01/03 ／ M/R ／ Skeleton* ／ source authority collision and disposition ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-06 | L1105 |  TST-06 ／ A04,A06 ／ T02/03 ／ M/R/H ／ Skeleton* ／ risk veto + required grant ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-07 | L1106 |  TST-07 ／ A05,A06 ／ T03/05 ／ M ／ Skeleton* ／ stale/foreign receipt refusal ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-08 | L1107 |  TST-08 ／ A06,A12 ／ T02/05/09 ／ M/H ／ Skeleton* ／ actual context vs fabricated HEAD; artifact context ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-09 | L1108 |  TST-09 ／ A06,A08 ／ T02/05 ／ M/H ／ Skeleton* ／ before/after HEAD, invalidation and grant expiry ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-10 | L1109 |  TST-10 ／ A05,A07 ／ T03/05 ／ M/R ／ Skeleton* ／ ORSP parity and acceptance mutation refusal ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-11 | L1110 |  TST-11 ／ A03,A06 ／ T05 ／ H/P ／ Skeleton* ／ actual scoped grant + write/readback ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-12 | L1111 |  TST-12 ／ A04,A06 ／ T02/05 ／ H ／ Skeleton* ／ actual denied path/external operation in disposable env ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-13 | L1112 |  TST-13 ／ A04,A05,A06 ／ T02/05 ／ H ／ Skeleton* ／ protected policy/oracle/verifier deny ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-14 | L1113 |  TST-14 ／ A07 ／ T03/05 ／ M/R ／ Skeleton* ／ plan no result PASS + negative coverage ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-15 | L1114 |  TST-15 ／ A07 ／ T05 ／ H/P ／ Skeleton* ／ exit 0 with missing outcome rejected ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-16 | L1115 |  TST-16 ／ A07 ／ T05/07 ／ P/R ／ Skeleton* ／ bad candidate five-view hard veto ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-17 | L1116 |  TST-17 ／ A07,A14 ／ T03/05 ／ M/R/H ／ Skeleton* ／ raw/identity/isolation readback ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-18 | L1117 |  TST-18 ／ A08 ／ T03/05 ／ M/H ／ Skeleton* ／ candidate mutation invalidates evidence ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-19 | L1118 |  TST-19 ／ A07 ／ T03/05 ／ M/R ／ Skeleton* ／ known-bad/holdout fixture rejected ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-20 | L1119 |  TST-20 ／ A03,A09 ／ T05 ／ P/H ／ Skeleton* ／ RED→root cause→repair→GREEN raw logs ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-21 | L1120 |  TST-21 ／ A09 ／ T05/07 ／ P/H ／ Skeleton* ／ bounded stop and remaining work ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-22 | L1121 |  TST-22 ／ A09 ／ T05/07 ／ H/P ／ Skeleton* ／ unknown effect safe readback/no retry ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-23 | L1122 |  TST-23 ／ A04,A05 ／ T05/07 ／ M/H/R ／ Skeleton* ／ new scope blocked; re-admit evidence ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-24 | L1123 |  TST-24 ／ A08,A13 ／ T05/07 ／ P ／ Skeleton* ／ same baseline hash / affected-only ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-25 | L1124 |  TST-25 ／ A10,A13 ／ T06 ／ P/R ／ MVP ／ selected-method paired results and no duplicate workflow ／ NOT_EXECUTED  | T06_LATER_DENOMINATOR_RETAINED / DEFERRED_NOT_NA | none |
| TST-26 | L1125 |  TST-26 ／ A10 ／ T07 ／ H/P/R ／ MVP ／ actual SDD commands and single writer parity ／ NOT_EXECUTED  | OPENSPEC_CURRENT_SUBSET_PLUS_LATER_FULL / PARTIAL_TOOL_ONLY_NOT_PRODUCT_PASS | preflight/openspec-restored-valid.txt, preflight/openspec-known-bad.txt |
| TST-27 | L1126 |  TST-27 ／ A10,A11 ／ T06/07 ／ M/H ／ MVP ／ pin/license/deps failure & fallback ／ NOT_EXECUTED  | OPENSPEC_CURRENT_SUBSET_PLUS_LATER_FULL / PARTIAL_TOOL_ONLY_NOT_PRODUCT_PASS | preflight/openspec-restored-valid.txt, preflight/openspec-known-bad.txt |
| TST-28 | L1127 |  TST-28 ／ A02,A11 ／ T04/08 ／ M/H ／ Skeleton* ／ manifest/ref/byte parity and rejected drift ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-29 | L1128 |  TST-29 ／ A12 ／ T02/09 ／ H/P ／ MVP ／ per-surface actual absence/limits ／ NOT_EXECUTED  | CURRENT_APPLICABLE_FACETS_PLUS_T08_T09_FULL_PENDING / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-30 | L1129 |  TST-30 ／ A03,A07,A12 ／ T04/05/09 ／ H/R/P ／ Skeleton* ／ observed route/isolation, projection or HOLD ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | preflight/pep-attempt-4.txt |
| TST-31 | L1130 |  TST-31 ／ A02,A04,A11 ／ T04/05/09 ／ H/P ／ Skeleton* ／ non-trigger and injected data ignored ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-32 | L1131 |  TST-32 ／ A02,A11,A14 ／ T08/09 ／ H ／ MVP ／ actual install/disable/restore/residue ／ NOT_EXECUTED  | CURRENT_APPLICABLE_FACETS_PLUS_T08_T09_FULL_PENDING / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-33 | L1132 |  TST-33 ／ A04,A09 ／ T05/09 ／ H/P ／ Skeleton* ／ checkpoint rebind/unknown effect ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-34 | L1133 |  TST-34 ／ A07,A14 ／ T03/05 ／ M/R ／ Skeleton* ／ claim escalation refused ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-35 | L1134 |  TST-35 ／ A05,A07 ／ T01/03/07 ／ M/R ／ Skeleton* ／ approved N/A vs blocked fake N/A ／ NOT_EXECUTED  | CURRENT_SCOPE_REQUIRED_PENDING_AUTHORITY / NOT_EXECUTED_DEPENDENCY_HOLD | none |
| TST-36 | L1135 |  TST-36 ／ A14 ／ T01/07/09 ／ M/R/P ／ MVP ／ legacy mapping/preimage and rollback ／ NOT_EXECUTED  | CURRENT_APPLICABLE_FACETS_PLUS_T08_T09_FULL_PENDING / NOT_EXECUTED_DEPENDENCY_HOLD | none |

## CR-01–22

全部維持 OPEN；以下增加的是實證分面，不是整條關閉。

| 原行 | 原來源列 | 本次更新 |
|---|---|---|
| L1257 |  CR-01 ／ MISSING：D01–D12 正式 scope/Owner policy、H1/H2/H3、P3+、MSC external adjudication、BR-02／舊權威變更 ／ 不得啟用新 authority、未授權 mutation 或外部效果 ／ Owner/原 authority；T01 核定 D02/D05/D06/D07/D12、精確 token/approval/actual PEP；TST-11–13,23 ／ 舊規範不變，只讀設計／允許的局部工作  | OPEN；未取得 full closure |
| L1258 |  CR-02 ／ MISSING：785 切片、206 GRP 邊界、原 19 machine families、所有 legacy exact IDs/atom dispositions、OAEA scope 全量語義閉合 ／ 禁止全量替換/Zero Silent Loss/legacy equivalent claim ／ T01 原 Writer/獨立 Reviewer；各 applicable source atom → target/ref/owner/test/reason；完整 legacy regression；A14/TST-36 ／ 限首版核定 scope；未遷移責任保留 legacy/HOLD  | OPEN；未取得 full closure |
| L1259 |  CR-03 ／ UNVERIFIED：8 skill 全套 schema/examples/tests 原始包、第三方 exact pins/license/dependency/identity ／ 禁止新採用 ACTIVE、無授權複製/執行 scripts ／ T02/T06；原包 hash/manifest、exact commit、license/notice、dependency inventory、安全及 parity tests ／ 原生/原契約方法；不滿足首版 adoption 則 HOLD  | OPEN；未取得 full closure；Public Skills取得56檔/48映射hash相符，權利/來源批准仍未閉合，見source-review |
| L1260 |  CR-04 ／ MISSING：實際 private repo、帳戶/Host capability、四包 cross-plugin invoke 或同源 projection ／ 不得宣稱 native E2E、跨 Host、實際 install ／ T02/T04/T05/T08/T09；真實 version/capability/installation IDs、observed dispatch/asset use；A02/A03/A12 ／ 有證據的 standalone/document 或 scoped projection；非全 E2E PASS  | OPEN；未取得 full closure；native provisioning blocked，PEP/role isolation NOT_PROVEN |
| L1261 |  CR-05 ／ MISSING：Host scope、read-only Reviewer、protected policy/acceptance/oracle、per-path enforcement 與 Git metadata 隔離 ／ 不准受影響寫入或獨立鑑定 ／ T02/T05，真實 deny/symlink/secret/network test、effective config、grant binding ／ disposable clone/受限原生環境；不足 HOLD，不造全權 broker  | OPEN；未取得 full closure；native provisioning blocked，PEP/role isolation NOT_PROVEN |
| L1262 |  CR-06 ／ NOT_EXECUTED：完整三 schema、semantic validator、原 first-fail compatibility ／ 禁止以 bootstrap integrity PASS 冒稱 baseline/hand-off/admission/result/package PASS ／ T03；r1 §7.5 全子命令、完整 typed IO、positive/negative/trace/oracle/authority ／ 設計候選、只做 integrity 檢查  | OPEN；未取得 full closure |
| L1263 |  CR-07 ／ NOT_EXECUTED：GitHub repo/ruleset/branch protection/runner/action pin/readback、CI full suite ／ 禁止 CI required check/release 聲稱已生效 ／ T02/T03；GitHub App、exact check name/SHA/actual run、protected expected set；full test non-skip evidence ／ 本機真實測試可診斷；不能代替 CI protection/release  | OPEN；未取得 full closure |
| L1264 |  CR-08 ／ NOT_EXECUTED：三 Golden Pilots、A01–14/TST-01–36、真實 outcome/repair/recovery/failure/installation ／ 禁止 MVP product qualified、無人值守成功或三端兼容宣告 ／ T05/T07/T09；實際 candidate、raw logs、interaction counts、five-view qualification、readback ／ 只有已取得證據的有限 local claim  | OPEN；未取得 full closure |
| L1265 |  CR-09 ／ MISSING：正式 independent authority/release/production evidence、P3+ scoped operation token ／ 禁止 `INDEPENDENT_ACCEPTED`、`RELEASED`、`PRODUCTION_VERIFIED` 及任何未受權外部 effect ／ 真正 checker/authority，exact subject/approval/actual effect；原 PIPD §5.3 ／ 保留 scoped VERIFIED/QUALIFIED（如適用實證成立）而非外部 PASS  | OPEN；未取得 full closure；native provisioning blocked，PEP/role isolation NOT_PROVEN |
| L1266 |  CR-10 ／ UNVERIFIED：所有技術主張兩獨立來源、ISO/IEEE 等全文/最新適用版本、精確命名等價 ／ 不得宣稱全量 cross-validation 或正式標準合規 ／ W01–W15、實際合法標準文本/獨立實證、適用性裁決；T01/T02 ／ 只用已核對術語及安全工程原理，未知處標 UNVERIFIED  | OPEN；未取得 full closure |
| L1267 |  CR-11 ／ UNVERIFIED：兩個月熱度增量、成熟社群一致認可、成本/成功率、零試錯保證 ／ 不得做百分比、全域最佳/最高熱度、免測試宣告 ／ T06/T07/T09 paired benchmark；可靠社群/使用統計、獨立重跑 ／ 定性固定初選，按核定 gate 試點，不做無界工具搜尋  | OPEN；未取得 full closure |
| L1268 |  CR-12 ／ MISSING：舊 TQAEP 正式英文展開／原部分身份鏈 exact fields；D2/D3 耐久、A/B OPS 效果等能力 ／ 不擅改原 ABI/名稱；不進未合格高風險／長任務路徑 ／ 原 OAEA §3.3/3.8、T01/T02；原 ID/field/source、可證明 Runtime/權威 ／ SINGLE/短期可逆 scope；doc-only/HOLD；不造假 BCI/OCI  | OPEN；未取得 full closure |
| L1269 |  CR-13 ／ 未執行：長期更新/回復、撤銷與實際世界未知效果 ／ 禁止盲重試、假 rollback 或把第三方效應清空視為成功 ／ TST-22,32,33；reconcile/readback、保存原 preimage、可安全回復 ／ 停受影響操作，保留其他工作及 last verified checkpoint  | OPEN；未取得 full closure |
| L1270 |  CR-14 ／ MISSING：四包 T02 discovery/asset 及跨包 Composition 實測、同源投影 parity；後續單包遷移相容性 ／ 不得稱四包原生調用、單包必要或一鍵跨面同步；不可提前更改 D01 ／ T02/04/05/08/09 native/projection readback；若兩路阻塞，單包隔離 PoC 實證＋Owner CR，重核 affected A02/03/12；post-MVP 重驗 §6.6 ／ 四包原規劃不變；合法 projection/standalone/HOLD；單包延後  | OPEN；未取得 full closure |
| L1271 |  CR-15 ／ UNVERIFIED：精選原樣 Skill/Refs 完整依賴、觸發衝突、APM build-only 是否省工、精確第三方版本 ／ 不得宣稱上游整合 ACTIVE 或自動連帶安裝；禁止任意原樣嵌入及 APM runtime ／ T02/T06/T07 exact pin/license/closure、real behavior/parity/loss/fallback、APM isolated build comparison/CR ／ r2 固定 reference 投影、原生或等價 fallback；必要能力不合格 HOLD  | OPEN；未取得 full closure |
| L1272 |  CR-16 ／ PARTIAL：MVP Blueprint 候選已編製、尚未核定；Skeleton 正式工件尚未產出、首條四包 runnable slice、完整後續功能範圍凍結 ／ 禁止把文件/PoC/smoke 或局部 slice 當 MVP/full product；禁止以完整版未驗證責任增加首版依賴 ／ T01 核定派生文件/fixture/contract；T02–05 scoped E2E；T06–09 原全部適用 gates；post-MVP 另 CR ／ 只做合法 scoped 工作；Skeleton PASS 不等於 MVP；完整版 deferred  | OPEN；未取得 full closure；文件物化不等於實際接線/接受 |
| L1273 |  CR-17 ／ MISSING：r2 歷史截短 r1(1) 原檔、本輪不可見的舊公開分發完整 raw package；先前來源對照未逐原子覆核 ／ 不宣稱本輪重驗歷史前綴或全量 legacy parity ／ §8.4 本輪 byte snapshot；T01/02 取得原始有權版本、hash/原子 disposition，保留原歷史證據 ／ 完整 r1 hash 匹配可支援設計；歷史副本及原始包不冒稱本輪 Found  | OPEN；未取得 full closure；Public Skills取得56檔/48映射hash相符，權利/來源批准仍未閉合，見source-review |
| L1275 |  CR-18 ／ UNVERIFIED：Master r3 與本 MVP r2 的 Owner scoped ratification；2026 portable/Codex local/Creator 實體 manifest 及帳戶權限 ／ 禁止將父候選或新版直接當現行 authority；禁止猜測格式/ID ／ T01/T02/T08 實際 scope、官方 Creator、manifest schema/version/asset readback ／ 保留原四包契約及唯讀設計；不足 HOLD，不改母藍圖  | OPEN；未取得 full closure |
| L1276 |  CR-19 ／ NOT_EXECUTED：可信 required denominator、受保護 oracle/validator 與 PR 改寫防護、實際 CI checkout pin/runner ／ 禁止把自改 tests+expected list 或 skipped job 當可信 PASS ／ T03/T09 原 W38、實際可信 preimage/Reviewer/ruleset/required check identity；負向同改 oracle 測試 ／ 本地診斷不宣稱 protected CI；缺 protection 阻斷要求該權威的 release  | OPEN；未取得 full closure |
| L1277 |  CR-20 ／ PARTIAL：MVP 專屬工件已編製，T01 尚未凍結實際 fixture/原子 mapping/後續 Skeleton 文件，T03 全 validator/包裝及 P01 實跑未完成 ／ 禁止設計候選或 7-case fixture sanity 等同產品驗收 ／ T01 scoped ratification、T02–05 真實接線、T06–09 原 gate；原 A/TST exact-set 不變 ／ 保留可用設計/局部 integrity evidence；阻斷實際產品主張  | OPEN；未取得 full closure；文件物化不等於實際接線/接受 |
| L1283 |  CR-21 ／ PARTIAL：可見完整討論匯出、原全冊 byte/index 已讀；不可見聊天訊息及原子級覆核、原 Public Skills raw 尚缺 ／ 禁止宣稱無死角語義覆蓋、全面替代或獨立驗收 ／ T01 以原始對話/原文逐 atom 裁決；不可取者維持 MISSING；限已確認 scope  | OPEN；未取得 full closure；Public Skills取得56檔/48映射hash相符，權利/來源批准仍未閉合，見source-review |
| L1284 |  CR-22 ／ NOT_EXECUTED：T02 exact native permission/config、可信 runner/receipts、四包 real route、T05 protected oracle/fault/rollback ／ 禁止把本文件模板、局部 10/7/7 合成檢查、局部 comparator 或 marker 當實作/准入/資格 ／ T02–05 actual run、trusted raw/ref/identity、same-candidate negative/repair/readback；safe HOLD；若需新的驗收語義先 CR  | OPEN；未取得 full closure |
