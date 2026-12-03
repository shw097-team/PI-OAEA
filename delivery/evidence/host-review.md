# PI-OAEA Host admission／唯讀安全審查

- 日期：2026-12-03（thread local timezone：Asia/Taipei）。
- Reviewer agent id：`01a23bdc-0353-7e61-8184-7aeed226c5ce`。
- 審查性質：source-bound logical／安全與 Host admission 審查；不是 IV&V、正式第三方鑑定、PASS_CHALLENGE 或授權簽署。
- 審查完成狀態：`PARTIAL`（已完成本次唯讀審查；未完成 Host enforcement 證明）。
- Host admission：`BLOCKED_EXTERNAL / HOLD`；T02 受影響准入未閉合，T03 產品施工尚未動工（據 Main 回報）。
- 本檔是審查後唯一另行獲准寫入的檔案。除保存本檔外，本 Reviewer 未寫檔、改 ACL／全域設定、安裝工具、啟動 elevated/backend、執行 mutation、使用網路或讀取 credential／auth／token。
- 四次 sandbox probe 全由 **Main** 執行，不是本 Reviewer 執行。本 Reviewer 據 thread 中的錯誤文字／raw 節錄及 Main 回報審查；沒有重跑 probe，也沒有直接讀取四份完整原始 log 檔。不宣稱已取得未提供的 command、exit code、raw-log SHA 或 sentinel SHA 值。

## 1. 範圍、權威與證據分層

本次受託核對 MP、walking skeleton r1 §5.5–5.8／§6.2–6.6、MVP r2 §8／§10，對照 thread 已提供的有效 workspace-write permission profile，分析 Main/product writer、Pilot executor、Reviewer／trusted runner 的 read/write 隔離、合法修復界線、source-freeze／探測與受阻施工的分界。後續依 Main 指示，未重做工具版本、schema 或 sandbox probe；只補充原 OAEA lease／耐久條款與 backend 的唯讀檔案 metadata 查核。

本文件區分：

1. **Reviewer 直接觀測**：來源 bytes SHA-256、指定章節文字、W junction／canonical target、指定目錄 ACL metadata、CLI shim 與安裝檔 metadata。
2. **Main 回報／thread 可見錯誤文字**：installed help 的 `-P` 能力、官方 main config.schema.json 內容、原配置的非秘密 `windows.sandbox=elevated` 值、四次 probe、script 未啟動、sentinel 未變。
3. **條件式工程判斷**：可能的原生 profile／ACL 修復方式與恢復前提；不是已驗證的實裝能力。

Owner 明示執行 MP 與並行授權，不等於所有原必要外部權威、Host PEP、lease 或 independent acceptance 均已取得。官方 main schema、工具輸出及候選配置屬 capability／SUPPORT 證據，不會自行成為 scoped grant。`PREDEV_READY` 不是 permission，schema 合格不是 actual admission。

## 2. Reviewer 實際唯讀工作與直接觀測

### 2.1 來源身份

以 `Get-FileHash -Algorithm SHA256` 直接讀檔，所得完整 bytes hashes：

| 檔案 | SHA-256 | 判讀 |
|---|---|---|
| PI-OAEA_OAEA_MP_v2026.12.03-r1.md | dfaced03928d69efe7eaa82ca584fea0976fe757edaeae06db29397093b5fafd | 本次審查 MP 身份；不是 Host receipt |
| PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md | 8bbd2a840a45f6a234873246983a7cbc496a19393707dbeb3693fae8b19bdb62 | 與 MP 指定接線 r1 hash 相符，屬內容相同別名 |
| PI-OAEA_MVP_藍圖_r2.md | b11c1c52dddf82ab09a57010556401bd85152746118901e5f51349b38c727bd7 | 與 MP 指定直接父本 hash 相符 |
| PI-OAEA_藍圖_r3.md | e57883abeb8918945f247613a46c8e7a7bcf79169d16f4ff74f8d93cfcb37783 | 與 MP 指定上位設計 hash 相符；本輪未做其全文語義審查 |

來源根：`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA`。hash 相符只證明本次讀到的檔案身份，不證明全部 legacy 原子需求、權威或批准已閉合。

### 2.2 W 與 ACL

使用 `Get-Item`、`ResolveLinkTarget($true)`、`Get-Acl` 做 metadata 查核，未執行 write／deny 測試：

- 名義 W：`C:\Projects\Agent_Workspace\PI-OAEA_Workspace`，屬 Junction。
- 實際 W：`C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace`。
- 檢查當時，實際 W、其 `PI-OAEA`、`protected`、`.local` 目錄存在；`pilot` 目錄不存在。這是當時 snapshot，不代表本檔保存時 Main 的目錄狀態仍完全相同。
- 實際 W 及上述現存角色目錄的 `DACL_PROTECTED=False`，有繼承的 `CodexSandboxUsers: Modify, Synchronize`、其他 SID 的 Modify，以及使用者／Administrators／SYSTEM 的 FullControl ACE。
- 名義 junction 路徑的 ACL 輸出與 canonical target 路徑不同，因此不得只根據別名 ACL 判定 target 已保護。
- 僅查了當前 shell 的帳號／SID 識別 metadata；未查 credential 材料，未證明各 agent／子進程的有效權限集合相同或不同。

結論限於：**尚未觀測到角色分離 ACL 證據；名稱 `protected` 本身不是保護。** 靜態 ACL 不是完整 effective-access 計算，也不能否定另一套真正生效的 sandbox 限制；但本次原生 sandbox 尚未成功啟動，沒有該限制的 actual deny 證明。

### 2.3 安裝檔／backend metadata

唯讀 `Get-Command codex` 與 CLI shim，觀測 CLI 路由至 npm 的 `@openai/codex/bin/codex.js`。在以下安裝根找到執行檔，未執行它們：

`C:\Users\user\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc`

| 相對安裝根路徑 | 觀測 bytes |
|---|---:|
| bin\codex.exe | 354558768 |
| codex-resources\codex-command-runner.exe | 8743216 |
| codex-resources\codex-windows-sandbox-setup.exe | 18793264 |

當時按 codex 與 sandbox／runner 名稱篩選的進程清單沒有匹配項；這不是所有 provisioning service 的完整盤點，也不能證明 on-demand backend 不存在。

**檔案存在只證明安裝 payload 存在，不證明 provisioning、service readiness、app runtime 接線或 native profile 已可用。** 未讀取原配置；`windows.sandbox=elevated` 是 Main 的明示非秘密回報。

### 2.4 操作記錄界線

上述有效讀取命令的工具回覆 exit code 為 0。一次來源定位用了錯誤 regex，產生 Invalid pattern，未形成有效來源清單；其後改用字串 Contains 排除目錄並成功定位。不得將失敗定位當作來源缺失證據。

原始 stdout／stderr 留在本 thread 工具記錄；本次未另建 raw-log 檔、未宣稱本文是完整 raw transcript，也未捏造 raw_sha256。

## 3. Main 執行的四次 probe：據回報審查

Main 表示候選 named profile 限 pilot write、protected read、假 sibling deny、network false；沒有碰真 token。候選 profile／script／完整 raw log 本輪未由 Reviewer 重新讀取或驗 hash。

| Attempt | Main 回報執行路徑／變更 | thread 提供的錯誤／結果 | Reviewer 可支持的判讀 |
|---|---|---|---|
| 1 | nested process | `windows sandbox failed: Restricted read-only access requires the elevated Windows sandbox backend` | 第一失敗在 sandbox/backend 能力接縫；不是 payload 的 deny |
| 2 | approved host process | 同 attempt1 | 不能將 nested execution 視為已證實的唯一根因；核准 host process 不等於 elevated Windows sandbox backend 已可用 |
| 3 | nested；Main 將已觀測的 `windows.sandbox=elevated` 值加至 W-local profile | `open sandbox provisioning service` | 只記錄原有錯誤節錄，不補造缺失前後文或 exit code |
| 4 | approved host process；同 W-local elevated 選擇 | `app runtime provisioning service is unavailable; refusing helper fallback` | 第一失敗已定位至 provisioning／app-runtime service 接縫；明示拒絕 helper fallback |

Main 明示：四次實際 probe script 均未啟動，四次 sentinel hashes 均未變；未安裝或全域修復 service，停止原策略。

因此：

- 未取得 read deny、write deny、network deny、Reviewer readonly、protected oracle 或 Git metadata 的成功負向測試。
- Sentinel 未變僅支持被核對 sentinel 的內容未觀測到改變；不能證明 payload 已被 PEP 擋下，也不能證明整個 filesystem／Host 無任何其他變化。
- 不知道未提供的各次 command、exit code、完整 error chain、script digest、sentinel digest；需由 Main 原始證據補鏈，不能在此填成成功收據。

## 4. 安全 RCA 與隔離 findings

### H-01：provisioning service 接縫受阻（Host admission blocker）

原配置據 Main 已是 elevated，並已在 W-local profile 明示；故不能再將「忘了設定 elevated」作為當前根因。attempt4 的直接錯誤支持 provisioning／app-runtime service 不可用、helper fallback 被拒的近因。

尚不能判定更底層原因是 service 未部署、未啟動、連線失效、app runtime 與 CLI 執行接縫不相容，或其他環境問題。安裝檔存在與 approved host process 成功啟動都不能補上這個證明。

四次無進展後停止原策略。不得自行啟動 setup、elevated backend、service、helper fallback；不得用 danger-full-access、bypass approval、移除必要 deny 或擴大權限使 probe 綠燈。

### H-02：現行 thread profile 不是 W-only／角色強制隔離證明

thread 提供的有效 workspace-write profile 對 `Documents\Codex` 還有廣泛寫入允許、root 有讀取允許。W 位於其下，不會因 junction 名稱或 cwd 改變而自動將其他 writable roots 撤銷。

- Main/product writer 不得在 freeze 後以自己的廣泛寫入權修改 policy、acceptance、可信 verifier／oracle、expected IDs 或 raw receipts。
- Pilot executor 必須只能改核定 target；不得改產品 validator、freeze、oracle、expected IDs、其他任務內容或取得 GitHub credential。
- Reviewer 行為遵守唯讀不等於 Host 強制唯讀；另起 agent／Skill 名稱不證明 SoD。
- 可信 runner 若執行不受信任候選程式，不能把自己的較高權限一併交給該程式；讀取 frozen oracle 與保存 protected receipts 的路徑亦須有實際控制。
- root read／pilot-only write 最多是寫入範圍意圖；不能據此主張秘密讀取隔離。本輪沒有、也不應用真 credential 作探測目標。

### H-03：合法修復候選，不是已驗證修復

**Native profile**：Main 已讀 installed help／schema，故可作 W-local diagnostic configuration 候選；但官方 main schema 與欄位存在不保證 installed runtime 實作一致。必須有有效配置讀回與 actual operation／deny／readback。不能將新啟動的候選 profile 說成已修改當前 thread 的有效權限。

**Windows ACL**：可以作另行授權的 Host 控制方案，但只有不同有效身分或真正受限的權限集合，才可能分開 Main、Pilot、Reviewer。共享同一有效身分／群組的角色名稱不會被 ACL 自動辨別。若改共同群組的 deny，可能同時阻擋 Main／Reviewer；還需處理 owner／WRITE_DAC、父目錄 rename／delete／replace、reparse／alternate path、Git metadata 等路徑。必須以各實際執行角色驗證，不能由靜態 ACL 推定。

本輪禁止 ACL／全域／機器 sandbox setup 變更，故以上均為待合法核定的條件式候選；沒有進行修復。

## 5. Authority、lease／耐久及施工分界

### 5.1 原規範適用

Owner 的本次 MP 啟動授權決定受權工程範圍，但不取代適用的原外部 authority、MSC ANALYZE→核定／freeze→MATERIALIZE、H1–H3／P3+／BR-02／D/R 義務。不得由工具輸出、schema、自填 JSON、非空 receipt 或 Reviewer 名稱創造批准。

來源身份已核對，不代表首條所有原子需求與全部 legacy source atoms 已覆核。CR-02 等原有未閉合事項不得因本文無聲關閉。本 Reviewer 沒有完成全部 legacy 分母或外部 authority 認證。

### 5.2 lease 是條件適用的硬門檻

原 OAEA §3.6 的 control family 在適用時要求 checkpoint／lease／revalidation／rollback；D2／D3 採原條款的 durable provider 要求。§5.3 明示必要長任務無 durable provider 時停止，或在另行合法授權的縮限 scope 下處理，不能刪掉 required checkpoint／resume。

不能僅因對話長、工程規模、多代理、30 分鐘示例或四次 probe 就推定具體 D2／D3 thresholds。本輪未取得並驗證全部原始 duration threshold 與本任務的正式適用性裁決，因此不給出虛構數值或風險降級。

反之，若本次受影響 scope 確實觸發該義務，普通 Codex session resume、Markdown checkpoint、named profile 或本檔都不能自動證明原生 durable lease 已成立。必要能力缺失則 HOLD；不得將同一長任務任意改名成短任務以規避原義務。sandbox provisioning error 與 lease 適用性是兩條不同證據鏈，不能互相代證。

### 5.3 目前允許與受阻分界

| 工作 | 本輪界線 |
|---|---|
| 唯讀原文／bytes hash／authority／適用性分析 | 可繼續於已授權讀取 scope；不能宣稱所有原子或權威已閉合 |
| T01 source inventory／freeze 設計 | 可形成候選；正式 scoped freeze／T01 EXIT 仍須相應權威、分母及 permission prerequisites 成立 |
| W-local 無秘密 diagnostic profile／disposable fixture | Main 原已進行；本 Reviewer不寫、不重跑。後續須由合法受權角色執行，不能代替有效 PEP |
| T02 isolation／grant EXIT | 未成立；backend provisioning 阻塞，actual deny／Reviewer readonly 未證明 |
| T03 產品施工 | 據 Main 尚未動工；受阻施工不得在 missing admission／必要 PEP 下啟動 |
| T04 候選包實際載入、T05 Pilot mutation／qualification | 受相依 gate 阻斷；marker／schema／文件不能代替 |
| GitHub／credential／外部效果 | 本 Reviewer完全未執行；本輪網路與 credential 禁令不因 MP 交付意圖而放寬 |
| 本審查紀錄保存 | 依使用者最後單獨授權，只寫指定 evidence\host-review.md；不是產品施工／sandbox 恢復 |

## 6. 具體恢復前提

必須以新的真實觀測閉合受影響義務，不以本文件批准施工：

1. **合法 Host 恢復**：Owner／Host 在另行明確授權範圍，以原生支援方式處理 provisioning／app-runtime 接縫；本任務不自行安裝、啟動或全域修復 service。取得同一 app／CLI／backend 的 readiness／可用讀回。僅看到 exe 不足。
2. **有效配置與身份**：綁定當前 installed runtime、W-local profile、canonical roots、執行角色、scope／expiry／revocation／budget；不複製 auth、不搬既有配置、不使用危險 bypass 或被拒 helper fallback。不能疊加兩套模式後自行假定均有效。
3. **Main／Pilot／Reviewer／runner 權限分離**：由真實 Host 控制保護 frozen sources／policy／acceptance／verifier／oracle／expected IDs／raw evidence；產品可改程式碼不等於可改可信 gate。Reviewer 對受審候選唯讀，其 findings 輸出不得反向取得候選寫權。
4. **實際執行 probe**：在無秘密 disposable fixtures 中，先證明腳本確實啟動，再取得合法操作成功、越權 read／write／network 拒絕與 before／after readback。涵蓋 W 外 sibling、protected copy、產品 validator、Git metadata、junction／替代路徑及 Reviewer readonly。不得用真 token 作探測。
5. **完整證據身份**：記 command／exit／原始 stdout-stderr／script與profile digest／candidate／environment／run／oracle／sentinel before-after；不同 profile、Host、候選或角色不能借舊 receipt。四次 provisioning 失敗不是 deny receipt。
6. **lease／durability 適用性閉合**：依原 D/R 條款作 source-bound 判定；若必要，取得合格 native provider 的 lease／checkpoint／revalidation／budget-stop／中斷與恢復實證；不足則受影響 scope 繼續 HOLD。
7. **重新 admission**：source／context／grant／profile／candidate currentness 與 required authority 齊全後，由實際 Receiver 重新准入受影響操作；依原依賴順序恢復 T02→T03→T04→T05，不直接跳到 mutation／qualification。

## 7. Verdict／claim ceiling／未涵蓋

### 可主張

> 本次 source-bound 唯讀安全審查已完成；指定父子來源 bytes 身份已核對，W junction 與 ACL／安裝 payload metadata 已觀測。依 Main 執行的四次失敗 probe 與 thread 錯誤節錄，已識別 sandbox provisioning／app-runtime service 阻塞。原生細粒度 PEP、角色強制隔離、actual deny 及必要 durable lease 均未因此得到證明。

### 不可主張

- T01／T02 全部 EXIT、actual permission／admission、W-only 強制執行、Reviewer 強制唯讀或 credential read isolation。
- 四次 deny PASS、network deny PASS、protected oracle／Git metadata tamper resistance PASS。
- 已施工／VERIFIED／QUALIFIED／CLOSED_ACCEPTED、完整 T03／MVP、正式安裝／release／production。
- IV&V、外部獨立 acceptance、INDEPENDENT_ACCEPTED 或 PASS_CHALLENGE。

### 未涵蓋

未重跑 probe；未驗四份完整 raw log／實際 profile bytes／sentinel SHA；未啟動／修復 provisioning service；未改 ACL；未完整分析所有進程 token 的 effective access；未讀 credential／auth／token；未使用網路；未執行產品／Pilot；未完成全部 legacy 原子分母、duration thresholds 或外部 authority 認證。沒有獨立 signer／canonical challenge validator。

本 Reviewer 的唯讀行為不會把目前廣泛 writable profile 變成強制唯讀。本文是 evidence-ready 審查紀錄與恢復清單，不是 grant、實際 Host receipt 或獨立鑑定。

## 8. Source anchors（實際本地來源）

### S1 — MP

`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_OAEA_MP_v2026.12.03-r1.md`

- L25–55：來源唯讀、W、canonicalize／junction／ACL／有效 sandbox、W 外配置停止界線。
- L57–84：權威、有界差異、Owner 啟動與真實准入、隔離／deny／readback、長任務耐久及禁危險繞過。
- L88–97：並行責任與 logical review 不冒稱 IV&V。
- L115–126：T01–05 依賴與真實負向／回復義務。
- L145–160：有限 RCA／重驗、安全停止、保留失敗。
- L164–180：凍結分母、exact evidence、適用 hard AND。
- L188–198：CLOSEOUT／HANDOFF 與 claim ceiling。

### S2 — walking skeleton r1（內容相同別名已驗 hash）

`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md`

- §5.5 L274–285：source freeze→admission→mutation→verification 順序。
- §5.6 L291–315：角色最小權限、actual denied／readback、缺 PEP／Reviewer isolation 的降級。
- §5.7 L321、386：未保護模板不改 target；完整 generated asset／installed bytes 身份。
- §5.8 L390–429：先 read-only；profile／sandbox 擇實測有效路徑；示例不建立可信權限；保護不足 HOLD。
- §6.2 L894–909：bytes、原子／authority、freeze acceptance／oracle／expected set、真實 policy；T01 EXIT。
- §6.3 L917–925：T02-b 實際允許／拒絕／網路／readonly／oracle／Git metadata；必要能力閉合。
- §6.4 L933–954：machine contracts、actual admission 與 protected exact-set；不得 mock Host gate。
- §6.5 L962–966：實際載入、投影不破壞分權、必要 reviewer／PEP。
- §6.6 L974–983：actual admission、deny 已證才 mutation、同 context 非獨立、reconcile／re-admission／rollback。

### S3 — MVP r2

`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_藍圖_r2.md`

- §8.1 L725–739：Owner 授權不代替必要外部審批／SoD、最小讀寫、revocation／budget／recovery。
- §8.2 L749–757：原 D/R／Concern、unknown materiality HOLD、D2／D3／P3+ 不降級。
- §8.3 L761–767：workspace 粒度不能推定 per-path；diff 不代替 PEP；真實 gate／例外資訊。
- §10.1 L853–855：same candidate／env／run／oracle、raw receipts；未保護 hash 不是防惡意篡改。
- §10.2 L859–867：五維必要 hard AND、blocked 不能標 N/A。
- §10.3 L871–889：logical/context-isolated／真正 independent 的不同 ceiling；不同 agent 名稱不證明 SoD。

### S4 — 原 OAEA source slice（本輪按行閱讀，未另做全檔 hash）

`C:\Users\user\Downloads\TPM\【1】PIPD\【3】OAEA\_20\OAEA_vol-05.md`

- SRC-00009 §2.1 L123–138：合法外部權威優先；工具／SUPPORT 非權威。
- SRC-00009 §3.5 L283–285：MSC ANALYZE／外部 adjudication／freeze／MATERIALIZE。
- SRC-00009 §3.6 L289–302：Hard minimum when applicable；checkpoint／lease／revalidation；D2／D3 durable provider 與原 thresholds。
- SRC-00009 §3.6 L306–320：missing／unknown／stale stop、admission、qualified provider、actual PEP、unknown-effect reconcile。
- SRC-00009 §5.3 L438–452：上游權威缺失、provider／PEP 缺失、mandatory long-running 缺 durable provider 的降級／禁止升格。

原直接來源亦以搜尋定位與對照：
`C:\Users\user\Downloads\TPM\【1】PIPD\【3】OAEA\【1】OAEA_藍圖\OAEA_藍圖_v3.0_r2.md`

- §3.6 L242–257；§5.3 L391–405，對應上述 RECP／durable／degrade 條款。

### S5 — 原 ECP carrier（僅相關搜尋切片，未全量重驗）

`C:\Users\user\Downloads\TPM\【1】PIPD\【2】PIPD-LS-SP\PIPD-LS-SP\【2】SKILLS_PLUGIN\SWOF_ECP_SKILLS_PLUGIN_v2.0.1.md`

- L55–62：單一 truth、Maker／Final Acceptor 分離、P3+ scoped Human approval。
- L1415：PLAN→MATERIALIZE_MINIMAL→BIND→LEASE→READY。
- L1514、1550：provider planning 的 timeout／retry／checkpoint／resume／long-running lease／budget／heartbeat／unknown-effect reconciliation。

以上 S4／S5 的已讀文字不能冒充全部原始 ECP／GRP 契約及 numeric duration thresholds 已逐條完成認證。

## 9. 保存及收束

使用者最後單獨授權只寫：
`C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\host-review.md`

保存前唯讀重驗 W target；`evidence` 存在且不是 reparse point，目標檔原不存在。只建立本檔，不建立目錄／副本／sidecar／其他輸出，不碰 credential。

本檔的 SHA-256 於保存完成後以 `Get-FileHash` 另行回報，不寫入自身內容以避免自我引用。完成檔案／hash 回報後結束審查；不再嘗試原策略或啟動 backend。
