# Final bounded logical export／claim review

- 日期：2026-12-03（Asia/Taipei）。
- Reviewer agent id：`01a23bdc-0353-7e61-8184-7aeed226c5ce`。
- 性質：bounded logical review；不是 IV&V、Host enforcement 測試、外部獨立接受或完整 export 安全認證。
- 結論：**可作附本審查的本地 HOLD checkpoint／恢復交接；不能作接受結案、產品合格或 GitHub 已交付的證明。**
- 必修：1 項 P2 證據歸屬文字精度修正，見 FR-01；未發現本範圍內需升格為 P0／P1 的具體錯誤。
- 本輪只建立本檔；未修改 CLOSEOUT／HANDOFF／raw、未重跑 probe、未啟動交付進程、未碰實際 credential／token、未用網路或進行新研究。

## 1. 嚴格讀取範圍與 snapshot

本次內容讀取限於：

1. `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\CLOSEOUT.md`
2. `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\HANDOFF.md`
3. `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\preflight` 的現存頂層 raw files。
4. `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\delivery\approval-rejection.json`

另只查了目錄／輸出路徑 metadata 以定位 raw 與確保唯一輸出未經其他 reparse point。未開啟 product source tree、staged files、Git history、交付腳本、候選 profile、marker／source-review／host-review 內容、來源 corpus 或任何 token 檔；先前審查不在本輪重做。

| 已讀文件 | SHA-256 |
|---|---|
| CLOSEOUT.md | ecb905e5b1f78ad12ff2953fc90c9ce09dd8e421a6c62d6b24cb6bc11d2e12a3 |
| HANDOFF.md | 2e1e6a41669541c263dfca5babda363a60ef71ed44105ba37da7df39f0dca28d |

最後一次有界讀取核對兩份文件 hash 均未變。後續文件變動使相應行號／snapshot 結論需重新綁定，不可直接借此給新版本無條件背書。

## 2. 已讀事實：四項核心 claim

### A. 四次 startup failure 均不是 deny PASS

直接讀到四份 raw：

| 原始證據（位於上述 evidence\preflight） | exit | 已讀結果 |
|---|---:|---|
| pep-attempt-1.txt L1–3 | 1 | Restricted read-only access requires the elevated Windows sandbox backend |
| pep-attempt-2.txt L1–4 | 1 | approved host process；同一 backend 錯誤 |
| pep-attempt-3.txt L1–4 | 1 | W-local 明示已觀測 elevated 設定後：open sandbox provisioning service |
| pep-attempt-4.txt L1–4 | 1 | app runtime provisioning service is unavailable; refusing helper fallback |

CLOSEOUT L68–86 正確限定四次未進 script、sentinel 未變不等於 actual deny；HANDOFF L29–52 同樣要求 script 確實執行與 actual allow／deny／readback 後才可產生新證據。四份 log 沒有 payload 成功輸出或拒絕測項結果。

這些 raw 支持 startup/provisioning failure，不支持 read／write／network deny PASS。sentinel 未變的敘述在本輪未直接重驗 sentinel 檔與 hash；本輪不把它升格為獨立否定性效果證明。保留 service 更底層原因未知，不將 helper fallback 拒絕改寫成可繞過路徑。

### B. T03–T05 尚未施工／未合格

CLOSEOUT L33–49 明列 T01／T02 PARTIAL/HOLD，T03 scoped/full NOT_EXECUTED，T04／T05 NOT_EXECUTED，沒有產品 validator／schema／suite、四 functional packages、qualified route 或 P01／P02 成果；HANDOFF L16–23、L123–139 保留後續工作。

文件未將 source inventory、marker、planning artifacts、OpenSpec validate 或多 agent logical review 升格成 T03–T05／MVP PASS。依 Main 在本 thread 的確認，T03–T05 未施工。因本輪未查產品樹／歷史，這不是獨立全量「不存在程式碼」鑑定。

### C. credential process 在啟動前被拒；remote 未知

直接讀到 approval-rejection.json L3–10：

- tool=functions.exec_command；process_started=false；token_read=false。
- verdict=HOLD_PERMISSION_REVIEW_REJECTED。
- reason 明示 no workaround、indirect execution 或 retry。
- remote_effect=NONE，語義限於該次被拒操作，不能推導遠端 Repo 不存在或全球遠端狀態已驗證。

CLOSEOUT L110–114、HANDOFF L59–70 正確表示指定進程未啟動、token 未讀、不換工具／憑證／搬 auth 繞過，需直接授權且仍須實際 execution approval；沒有填造 owner／URL／remote SHA。Main 在最後指示再確認：GitHub 沒有 process 啟動，token 未讀，remote 未知。

本輪只讀拒絕紀錄與文件，沒有讀 token 檔、交付腳本或 auth。此 JSON 是可讀本地紀錄，不是 Reviewer 重新執行或外部簽署的 Host receipt。

### D. OpenSpec valid／bad／restore 只支持 tool subset

- openspec-valid.txt L1–10：strict validate，exit=0，valid=true。
- openspec-known-bad.txt L1–17：臨時派生 spec 缺 scenario，exit=1、valid=false，錯誤指向 source-bound-construction/spec.md。
- openspec-restore.txt L1–3：preimage 與 restored hash 相同，equal=True；**沒有 command／exit 欄位**。
- openspec-restored-valid.txt L1–10：還原後 strict validate，exit=0、valid=true。
- openspec-status.txt L43–49：isPlanningComplete=true／isComplete=true，nextSteps 卻明示需另查 implementation progress，不能當施工 tasks 完成。

CLOSEOUT L94–102、HANDOFF L94–97／L115 正確把這些限定為 construction-tool／change 格式檢查，而非 P01 RED→repair→GREEN、product oracle calibration、完整 T07／A10、native route 或 mutation permission。只有下述 exit 歸屬文字需精確修正。

## 3. 必修 finding

### FR-01 — [P2] 還原檔案與還原後 validate 的 exit 證據歸屬需拆開

- 路徑：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace\PI-OAEA\delivery\HANDOFF.md`
- 行號：L94–95。
- 現文關鍵：`restore exact bytes：exit 0`。
- 已讀依據：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\preflight\openspec-restore.txt` L1–3 只有 hash equality，沒有還原命令或 exit；exit=0 實際出自 `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\preflight\openspec-restored-valid.txt` L1–10 的還原後 strict validation。
- 判讀：現文至少有可被誤讀為「還原操作本身的 exit 已記錄為 0」的證據歸屬不精確。這不是發現還原失敗，也不是否定 tool subset 結果。
- 必修建議替換：

> Observed strict validation：exit 0；known-bad derived spec validation：exit 1。還原紀錄顯示 preimage/restored SHA-256 相同、equal=True；還原後再次 strict validation：exit 0。還原紀錄本身未保存 command/exit。

- 修補方式：由 Main 只修交接文字／證據引用，不改 raw、不新增捏造 exit、不重跑 probe。之後記錄新 HANDOFF hash。
- 影響：可立即凍結「附本 finding、仍為 HOLD」的 checkpoint；不能宣稱交接文件已無任何待修 claim。正式無保留交接文字需閉合此項。
- 本 Reviewer 未直接修改該文件，遵守只可寫本 review 檔的限制。

## 4. 秘密線索與 export ceiling

對兩份文件、全部本輪已讀 preflight raw 及拒絕 JSON 共 **28 檔** 做內容檢視與有限 known-pattern 掃描：GitHub token、常見 OpenAI key、AWS access-key id、private-key header、JWT、Authorization bearer/token value；命中數 **0**。未輸出任何可能的秘密值，也未碰實際 token。

已見的 metadata 線索，而非 token 值：

- HANDOFF L62–65 與 approval-rejection.json L9 包含指定 credential 檔案的完整 locator／帳戶識別性檔名。
- raw help／version 警告含本機使用者路徑、.codex/tmp 與 .npmrc locator；它們不是已讀取的 auth／.npmrc 內容。
- raw help 列出危險 flags 只是 CLI 說明文字，不是已執行 bypass 的證據。

這些 metadata 是否可提供特定外部收件者，須由 Main 的 export allowlist／去識別決策處理；不能僅因不是 token 就無條件公開。

**此檢查不等於全 repo／全部 push 歷史／任意格式 secret-free 證明。** 本輪沒有查：

- CLOSEOUT L134–137 所述 export copies、全部 staged files／Git history、source rights／donor 授權。
- HANDOFF L72–73 所述未執行交付腳本是否「沒有保存 secret」。該句本輪只視為 Main 的範圍聲明，不是 Reviewer 已驗證的腳本安全結論。
- GH ZIP checksum／官方 provenance、source atoms／legacy 分母／全部 marker 結果等文件中的其他事項。

上述屬 NOT_COVERED，不捏造成已發現洩密、缺檔或錯誤。未讀到明文 token，也不因此批准未來 push。需要外部交付時仍應另審實際 allowlist、staged files 與全部待 push 歷史，通過真正 execution approval；本次不進行該工作。

## 5. 其他文字判讀與未新增的 findings

- CLOSEOUT L75 的「缺少 W 隔離 profile 的 backend 設定」與 pep-attempt-3.txt L2 的 scoped RCA 相符；不應外推為「原使用者配置未設 elevated」或「已修好 backend」。現文後續有保留 service 不可用及未知根因，未據此新增缺陷。
- CLOSEOUT L114 使用 export locator `diagnostics/github-approval-rejection.json`；本輪只讀 canonical `evidence\delivery\approval-rejection.json`，未查 export copy，故未證明兩者相同，也不宣稱該 locator 缺檔。
- 本輪沒有發現四次 startup 被冒稱 deny PASS、T03–T05 被冒稱施工完成、GitHub process 被冒稱啟動／token 被讀／遠端已知，或 OpenSpec 被冒稱產品 PASS。
- 文件明示兩位 reviewer 屬 native logical review，不是 OS 強制唯讀或 IV&V，與本次 ceiling 相符。

## 6. 最終裁決與交接條件

**可作 HOLD 交接：是，但只限附帶 FR-01 與本次 NOT_COVERED 的本地恢復 checkpoint。**

可主張：四次 startup failure 有 raw；沒有 actual deny PASS；T03–T05 未施工／未合格；指定 GitHub 進程啟動前被拒、token 未讀、remote 未知；OpenSpec 只有工具子集 valid／known-bad／hash restore／restored-valid 證據；採停止、不繞過與待合法恢復。

不可主張：CLOSED_ACCEPTED、EXECUTION_ADMITTED、有效 PEP／角色隔離、產品 VERIFIED／QUALIFIED、IV&V／INDEPENDENT_ACCEPTED、已安全批准整包 export、GitHub 已交付或任何遠端 Repo 存在性結論。

恢復仍依 HANDOFF：另行合法處理 Host provisioning、有效角色限制與 actual allow／deny／readback；核對 grant／expiry／D/R／適用 lease；重新 Receiver admission 後按原依賴施工。GitHub 是獨立直接授權與 execution approval 前提，不能換工具／憑證繞過，也不能用其批准替代工程准入。

## 7. 關鍵 raw 身份（本輪實讀）

以下路徑均以 `C:\Projects\Agent_Workspace\PI-OAEA_Workspace` 為根：

| 相對根路徑 | SHA-256 |
|---|---|
| evidence\preflight\pep-attempt-1.txt | 1b454c4dd9eef1a5c210c87be9708bfe46cab76bf3c1972b8fec0c59dc2c07de |
| evidence\preflight\pep-attempt-2.txt | 9396ca2433a48a916f760abf26bd3a09d8226a2a26e9661f6c29f8839db2db37 |
| evidence\preflight\pep-attempt-3.txt | 56b6eb5fed63802f98f747e03bc75c4b32d4e10cc83c83ffc30e4370d6ba9d08 |
| evidence\preflight\pep-attempt-4.txt | 51222a7401081efcd94e5444a6358807e9f0933992a372cbfd1debeb7cf7c8aa |
| evidence\preflight\openspec-valid.txt | e2a7a0cab1fa405cd6313f03f25ef75ebbadc9cd59f9e5b2a11088298b2d4478 |
| evidence\preflight\openspec-known-bad.txt | 42197df7b084819cd0c2a50842aba71b75f835a6bb6b55245eab7b574b331a04 |
| evidence\preflight\openspec-restore.txt | 9e9266e0c56ea82511a6c90503bbdceb42cfe5012ee5ae491a19270b99e3851b |
| evidence\preflight\openspec-restored-valid.txt | 6d00fd2589e700d9f680ae7521da1478b33ca291f7d030f59cdf467841386808 |
| evidence\preflight\openspec-status.txt | 87ffd60f729a1778a020287f3a2f3746ec70f406a3e31cf628324dcffa03726a |
| evidence\delivery\approval-rejection.json | 2b8c4309f247d03d7bdf754ef551f2af80779595a63f04969a6baac2611d0989 |

本輪未重新執行上述命令；這些是已存在證據檔的身份與內容審查，不是獨立事件重現或不可篡改認證。

## 8. 唯一寫入與收束

僅建立 `C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\final-claim-review.md`。本檔 hash 於寫入／逐 bytes 讀回後另行回報，不內嵌自身 hash。交接文件與 raw 均保持未修改；至此結束本次 bounded review。
