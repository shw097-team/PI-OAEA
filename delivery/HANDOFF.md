# PI-OAEA｜可恢復交接

## 2026-12-03 MP finalization r3

- Sole active MP: `delivery/MP/PI-OAEA_MVP_OAEA-MP_v2026.12.03-r3.md`
  (`FINAL_ACTIVE`). Exact SHA-256 and bytes are in `delivery/MP_ENTRY.md`
  and `delivery/MP/MP_FINALIZATION_RECEIPT.json`.
- The delegation envelope in MP §0.2 removes the second internal approval
  loop; A/B/C lanes are executable, D is conditional on T01+T02, E is limited
  to the authorized public repo.
- Product remains `FAIL_CLOSED / HOLD`; this handoff does not change T01–T09
  engineering status.
- Audit: `delivery/MP/MP_AUDIT_EVIDENCE_v2026.12.03-r3.md`.


**2026-12-03（Asia/Taipei）｜FAIL_CLOSED / HOLD**

接收對象：具備合法 Host 管理權限的 Owner/Receiver，以及後續 Codex Main Agent。
本次僅有本地診斷與來源工程紀錄；不是完整 MVP 或可安裝產品。

## 當前交付狀態（取代下方較早目標的交付裁決）

使用者已指定 **`shw097-team/PI-OAEA`**，並在確認其為 Public 後
直接授權向該公開 Repo 交付。這只改變本次交付位置／可見性，
不變更工程准入、原驗收、第三方權利或正式 release 裁決。

- Repo ID `1482169343`；organization ID `261346351`；default branch `main`。
- 已實讀 Public、可 push/admin、未 archived/disabled；乾淨 preflight 未見任何 heads。
- 不再嘗試個人 `shw097/PI-OAEA`，不建立新 Repo、不改可見性、不強制覆寫。
- **目前：公開 checkpoint 已實際上推，API exact SHA、independent Git ref 與兩份文件 blobs 已讀回一致。**
- 已驗 checkpoint：[`4924c21bf59aa7d11a77abb5be416166d73141b5`](https://github.com/shw097-team/PI-OAEA/commit/4924c21bf59aa7d11a77abb5be416166d73141b5)，`refs/heads/main`，Public；觀測時間 `2026-12-03T13:34:16.4976104Z`。
- 這是本次文件更新前已驗證的 checkpoint，不冒稱文件自身的 SHA。最終 reporting commit/ref/blobs 以再次 push 後的 W-local／outputs 外部 receipt 為準，避免 self-hash cycle。
- 工程仍 **FAIL_CLOSED / HOLD**；四功能包及 P01/P02 尚未合格。

下方個人 Repo 的 403、較早「僅私人／未 push」記錄是歷史，不能當目前目標的
permission 結論。當前機器可讀交付 view：`evidence/delivery-target/status.json`。

## 1. 真實位置與能用／不能用

- W：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace`
- repo：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA`
- raw：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence`
- actual OpenSpec change：`pi-oaea-mvp-skeleton`，OpenSpec `2.0.0`。
- 本地 Git branch：`main`；commit 請在該 repo `git rev-parse HEAD` 實讀。
- **當前交付：`shw097-team/PI-OAEA`（Public，使用者明示核定），`main`；已驗checkpoint `4924c21bf59aa7d11a77abb5be416166d73141b5`，最終報告commit見外部receipt。已驗證操作者 `shw097`，不是目標 Repo owner。**
- 四 functional packages、standalone 觸發、native composition/projection、P01/P02：
  均未合格、沒有可提供的產品安裝/使用命令。
- marker 僅為無腳本候選資料探測，不是四個主 Plugin。
- marker：四包靜態檔案已保存；marketplace metadata註冊/list可見，但plugin
  `installed/available`均空，PI maker install not found；其餘三包未安裝，
  fresh-session loaded/trigger未證。當前 `source:42` catalog為負向診斷輸入，
  不可拿來安裝；見 `evidence/marker-probe/final-summary.md`。
- 原正式 Plugins 未停用、未卸載；Downloads 中原藍圖未改。

依賴觀測而非全量合格 lock：`observed-tools.json`。GH portable ZIP 已鎖 checksum；
jsonschema `4.26.0`、PyYAML `6.0.3` 僅 metadata observed，未自動變成 ACTIVE。
沒有完整 machine suite，CI 未啟用/未驗 protection。

## 2. 接收端第一步：解除真正 blocker

### A. Host provisioning／PEP

先讀 `evidence/preflight/pep-attempt-4.txt` 及 `evidence/host-review.md`。
最後錯誤為：

```text
app runtime provisioning service is unavailable; refusing helper fallback
```

本次不得繼續同策略盲重試。由 Owner/Host **另行合法授權**處理 provisioning
接縫；不等於授權本 Agent 啟動 setup、改全域 service/ACL 或使用 helper fallback。
僅有 `codex-windows-sandbox-setup.exe` 存在不代表 service 可用。

恢復後：

1. 讀回同一 app/CLI/backend 實際可用及 current policy。
2. 重核 W junction/canonical roots、grant/expiry/revocation/budget 與原 D/R/Concern。
3. 在 W-local profile 內重驗 Pilot-only write、必要 read、secret root deny、
   product verifier/policy/oracle/expected IDs/raw receipts/Git metadata 的禁止寫入。
4. 同時驗證 junction/替代路徑、網路與 Reviewer candidate-readonly，並實際 allow/deny/readback。
5. script **確實執行**後才可產生 deny 證據；這四次 startup failure 不可重用作 PASS。
6. 重新 actual Receiver admission，閉合 T01/T02，再依序 T03→T04→T05。

`diagnostics/probe_pep.py.txt`、`pilot-probe.config.toml.txt` 保留本次診斷輸入。
它們是候選 probe，尚未證明有效，**不是可信 grant**；
正式恢復還須補齊上述更完整分母，不能只跑現有六項。

長任務 durable provider/lease 若按原條款適用，仍須真正證明；
Markdown checkpoint、普通 resume 或本次多 agent 都不自動滿足。

### B. 當前 Public Repo 交付

使用者已對指定 credential 的受限使用及 **公開 `shw097-team/PI-OAEA`** 交付
分別直接明示。原私人限制只在此指定交付上由新的授權取代；
不代表全量產品／第三方 raw sources 的公開 release。

已驗 Repo ID `1482169343`、organization ID `261346351`、Public、main、
push/admin、未 archived/disabled；乾淨 preflight 無 heads。只可 ordinary
non-force `HEAD:refs/heads/main`；不改其他分支、tags、settings 或其他 Repo。
已完成 checkpoint `4924c21bf59aa7d11a77abb5be416166d73141b5` 的 non-force push、API exact SHA + independent Git ref + Markdown blobs 讀回；本報告更新再經相同流程。

W `.local/deliver_target.ps1` 專供此固定組織目標，不再用
`.local/delivery.ps1` 建立個人 Repo。每次 push 必須重新通過 clean-current-commit
export 與 public export review；憑證只在受限進程記憶體使用，finally 清除。
若 push 不確認，先 readback reconcile，不 force 或猜成功。

歷史個人 `shw097/PI-OAEA` 的 403/404 receipts 原樣保留；它們不證此目標無法上推。
前次因 Public 未核定而停止的 preflight，也由本次明示公開授權解除。
當前 status 在 `evidence/delivery-target/status.json`；token 值勿貼入聊天。

## 3. 最小復現：僅已成功的工具範圍

在 PowerShell 中，將命令的工作目錄明確設為上述 product repo：

```powershell
$W = 'C:\Projects\Agent_Workspace\PI-OAEA_Workspace'
$env:TEMP = "$W\.local\tmp"
$env:TMP = $env:TEMP
$env:XDG_CONFIG_HOME = "$W\.local\xdg-config"
$env:XDG_DATA_HOME = "$W\.local\xdg-data"
$env:OPENSPEC_TELEMETRY = '0'
$env:DO_NOT_TRACK = '1'
$env:CI = 'true'
Set-Location -LiteralPath "$W\PI-OAEA"
openspec validate pi-oaea-mvp-skeleton --strict --json --no-interactive
git status --porcelain=v1 --untracked-files=all
git rev-parse HEAD
```

Observed strict validation：exit 0；known-bad derived spec validation：exit 1。
還原紀錄顯示 preimage/restored SHA-256 相同、equal=True；
還原後再次 strict validation：exit 0。還原紀錄本身未保存 command/exit。
原始命令/結果在 `evidence/preflight/`。
這是 construction-tool 格式檢查，不授權 mutation、不證產品語義或 native route。
不要 archive change：tasks 尚未完成。

## 4. MVP r2 精確實證回寫／返修／升級矩陣

下表 `MVP@r2` 一律精確指：

`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_藍圖_r2.md`

版本 `v2026.12.03-r2`，完整 SHA-256
`b11c1c52dddf82ab09a57010556401bd85152746118901e5f51349b38c727bd7`。
所有建議僅候選，**未改原 SSOT、未核定重大遷移**。

| finding_id | exact source anchor | 原假設 | 真實 observed / evidence | RCA/影響 | 決策與具體建議文字 | affected IDs | regression/rollback | authority/status |
|---|---|---|---|---|---|---|---|---|
| FIND-01 | MVP@r2 §8.3 L759–764、§10.3 L869–878 | 原生 Host 可強制分權後施工 | native startup 4 次未進 script；`pep-attempt-4.txt`、`host-review.md` | provisioning 接縫不可用；不是 role permission 已拒絕 | KEEP 原 gate；REPAIR runbook：增加「先證明 native provisioning 可用；startup fail 不算 deny，停受影響施工」 | D05/D07；T02/T05；A04/A06；TST-12/13/17/30；CR-04/05/09 | 恢復後 actual allow/deny/readback；保留四次 failure，不改 oracle | 候選；Host authority needed |
| FIND-02 | MVP@r2 §8.3 L759–764、§13.6 L1452–1495 | 可隔離 profile 且不搬既有登入 | 空 W profile 缺 elevated；加入已觀測非秘密 backend 後，仍 service unavailable | isolated CODEX_HOME 不會繼承必要 backend；auth 不應複製 | REPAIR 操作建議：「白名單明示必要非秘密設定，再核對有效 backend；禁止複製 auth 或整份使用者 config」 | T02；A04/A06；TST-12/13；CR-04/09 | 檢查 isolated config+backend；移除本輪 profile 即回復，不改全域 | 候選；不得以此宣稱已修好 PEP |
| FIND-03 | MVP@r2 §6.2 L620–637、§13.6 L1452–1495 | Creator/native packaging 能由本機證明 | 可讀 curated create-plugin skill；獨立 bundled helper 未找到；marker 結果另錄 | skill 可用不等於 helper/四包載入可用 | KEEP 四包與 route gate；DEFER 實體可用性結論；不得直接改 Unified 或 handcraft 後宣稱 native Creator PASS | D01/D03；T02/T04；A02/A03；TST-28/30/31；CR-04/05 | 四 marker fresh-session、各實質包/negative/rollback 仍待驗 | NOT_PROVEN |
| FIND-04 | MVP@r2 §7.5 L693–717、§5.4 L1354–1369 | schema/validator 在 T03 合格後支援實質包 | T01/T02 未 exit，T03 正確保持 NOT_EXECUTED | 缺 admission 不能以碼量代替 | KEEP；沒有 schema 效果實證，不提供虛構性能或放寬 validator patch | T03/T04；A05/A14；TST-01/03–19/34/35 | 待 trusted exact-set/known-good/known-bad；保留 scoped/full 分面 | DEFER，非 N/A |
| FIND-05 | MVP@r2 §5.1 L495–510、§13.2 L1391–1399 | OpenSpec 原 T07 conditional | MP 額外 scoped 指令；實跑 2.0.0 init/new/strict，bad 拒、exact restore 後通過 | 提前只管理 product change；planning complete 不等施工完成 | UPGRADE 候選限定文字：「產品施工 repo 可採 OpenSpec change 管理；PI/原驗收為唯一語義，P01 不裝；status 完成不得替代 tasks/evidence」 | D06/D09；T02；TST-26/27 適用子集；CR-10/11 | strict valid/bad/restore logs；不 archive、無全域 hooks | 本次 Owner scoped 操作採用；父本正式改文未核定 |
| FIND-06 | MVP@r2 §3.5 L150–165、§12 L913–926 | 歷史 raw Public Skills 缺失 | source-review：56檔在場、48映射 destination hash 相符；缺 referenced owner approval、LICENSE/NOTICE 正文 | 歷史缺檔敘述過時，但內部一致不證 provenance/重分發權 | REPAIR 精確建議：「raw 候選已取得；來源認證、衍生批准、授權正文與全量 parity 仍未閉合；不 export donor」 | D02/D12；T01；A14；TST-36；CR-03/17/21 | 再驗 mapping+原批准/rights；保留舊正式包不變 | 有取得證據；權威/權利 HOLD |
| FIND-07 | MVP@r2 §13.6 L1452–1495、§10.3 L869–878 | 原生多 agent 與真正 review isolation 可各自驗 | 兩個真實 subagents 平行回傳；`delegation.json`；外層 write scope 相同 | native dispatch 可觀測；logical review 不等 IV&V | KEEP；補寫「delegation 與強制 isolation 是兩個 predicate，不得互換」 | D03/D05；T02/T05；TST-17/30 | 回查 native task IDs+actual permission deny；不重標獨立接受 | logical review only |
| FIND-08 | MVP@r2 §15.1 L1597–1604、§6.10 L2067–2087 | private deployment/readback 為實際外部效果 | 操作者shw097已驗；使用者另指定shw097-team/PI-OAEA並明示Public交付；Repo ID/private=false/push/default main已讀回，已驗公開checkpoint 4924c21bf59a | 舊個人目標403與組織Repo push為不同權限；公開交付由後續直接授權核定 | KEEP 部署/交付分界；REPAIR：「直接授權與遠端API permission為不同gate；可記已驗owner，不猜Repo/remote SHA；403後先reconcile再HOLD」 | T08/T09；A11/A12/A14；CR-01/08；本輪G5 | explicit approval→identity→absence→safe create/push→exact ref/blob；未知效果reconcile | Public checkpoint exact ref/blobs已驗；工程HOLD；最終報告receipt外置 |
| FIND-09 | MVP@r2 §14.4 L1575–1591 | 效益/成本用實測比較 | 只有工具 durationMs，無完成 Pilot/paired benchmark | 工具毫秒不是端到端時間/成本 | DEFER：不提供虛構節省比例、token費用或全產品可用性數字 | A13；TST-24/25；CR-14/15 | 後續同版同環境 paired measurement | NOT_MEASURED |
| FIND-10 | MVP@r2 §10.1 L851–855、§7.1 L643–656 | raw refs 綁 exact bytes/hash | 首次 staging 有82檔 local/staged bytes不同，見 W `evidence/export-byte-normalization-before.json` | Git text/CRLF正規化會破壞raw evidence identity | REPAIR 工程設定：本repo `.gitattributes` 使用 `* -text`，重stage後逐blob核對；不改原oracle/source | D08；T01/T02；A14；TST-17/18 | staged/working bytes逐一相等才可commit；原始mismatch記錄保留 | 本地候選修補，非產品gate PASS |
| FIND-11 | MVP@r2 §6.2 L620–637、§13.6 L1452–1495 | native catalog有效性由實際discovery證明 | marker metadata add/list成功，null/numeric source被接受；plugin list空、install not found | registration/parser接縫成功不代表source解析/載入成功；不據此斷言平台漏洞 | KEEP；REPAIR runbook：「凍結官方或實裝可證catalog結構，逐包discovery/loaded/trigger讀回；負樣本不得當有效catalog」 | D01/D03；T02/T04；A02/A03；TST-28/30/31；CR-04/05 | 修復catalog後另建有效候選，不覆寫raw負樣本；fresh-session/disable/restore仍待驗 | bounded probe HOLD；非T04 |

## 5. 同源接續與回復

1. T01：完成首條 source atoms→原 IDs→role/field/oracle/disposition，核定適用
   D/R/Concern/外部批准，凍結 acceptance/required set；CR-02/21 保留。
2. T02：恢復 native service、真實 PEP/SoD、四 marker discovery/route/rollback、
   necessary dependency pin/license/hash qualification。
3. T03：三 schema families、五 validator 子命令（handoff 兩 stage）、strict parse、
   全首條 machine exact-set；完整 T03 分母另保留，不把未實作指令 exit 0。
4. T04：四指定 slug functional packages、shared assets exact-set、
   standalone/negative/both OAEA modes；真正 native composition 或合格 ROLE_PROJECTION。
5. T05：原 P01 七個正向及必需負向，實際四責任、Receiver admission、
   known-bad→RCA→repair→新 identity→重驗、五維、baseline reuse、
   stale/expiry/unknown effect/checkpoint/rollback。P02 只有合法核定才替代。
6. T06：固定 Matt/gstack/Superpowers 必要選段，pin/license/實測 parity；
   donor 不變第二 Writer/Runtime，不整套 bootstrap。
7. T07：條件 OpenSpec Brownfield/既有 Spec Kit 的完整相容及失敗拒收；
   本次 product tool 子集不替代 T07 full。
8. T08–T09：正式四私人包、Chat/Work/Codex 分別真實部署/停用/回復、
   P02/P03、適用 CI protection與原 legacy 全量 qualification；Unified 留 Post-MVP。

回復：本次未修改原來源/舊正式包；OpenSpec fault 已 exact-byte 還原。
W-local profile、portable工具及 marker 候選原位保留供證據，不自動遞迴刪除。
實際 marker disable/restore 若有，以其原 raw 為準；不得擴大到正式資產。

Reopen 條件：Host provisioning/PEP 有真實證據、必要 approval/currentness 有效，
再重讀 checkpoint 與 actual effects、remaining budget，進行 affected-only
re-admission/requalification。GitHub Public 交付另已獲明示授權，見目前 status；無論交付是否成功，都不能代替工程准入。

## 補記：使用者再次授權後的實際重試

- `2026-12-03T13:16:43.4044930Z`：直接使用同一指定憑證再次呼叫私人建立 API；回傳 **HTTP 403 / TOKEN_PERMISSION_DENIED**。
- 此固定分類只在回應符合 `Resource not accessible by personal access token` 時產生；沒有輸出或保存任意外部錯誤正文或 token。確切缺少的 permission／帳號政策仍未判定。
- `2026-12-03T13:16:43.9908877Z`：authenticated lookup 再次 HTTP 404；未確認建立、未 push。
- 該次舊個人目標需解決的 token 建立權限，不等於目前指定組織 Repo 的 push 權限。該次未換帳號或擅自改用 public；後續另已明示核定本文頂端的公開目標。工程仍 HOLD。
