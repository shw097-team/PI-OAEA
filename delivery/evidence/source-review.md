## 裁決

**可繼續有限來源凍結、OpenSpec 派生文件與不執行腳本的 marker discovery；不得宣告 T01 EXIT，更不得越過 PEP 進入產品 T03–05。**

依主線回報，PEP 已因 provisioning service unavailable 明確拒絕，且拒絕 helper fallback。這是**實際執行前提阻塞**，不是補一份候選 receipt 能解除；不建議繞過或安裝全域 service。本 Reviewer 全程唯讀，未寫檔、未連網、未碰 credential。

以下 `B` 精確指：
`C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_MVP_VERTICAL_SLICE_WALKING_SKELETON_r1.md`

## 來源核對結果

### 1. 首條 P01 的權威不能由文件自授

- **B:L60–64、L106**：D02/D05/D06/D07/D12、H1–H3、P3+、MSC 外部核定及 BR-02 不因一次啟動而免除。
- **B:L894–909**：T01 必須真正閉合來源、首條適用原子、D/risk applicability、protected oracle、完整分母 disposition、合法 policy 與 permission prerequisites。**候選物化≠freeze**。
- `C:\Users\user\Downloads\TPM\【1】PIPD\PI-OAEA\PI-OAEA_OAEA_MP_v2026.12.03-r1.md` **L59–61、L70–84**：MP 啟動提供有界委派意圖，但明確不替代原條款外部批准、actual admission 或 PEP。

**因此：**不應把所有外部接受／release 都提前變成 P01 開工門檻；但凡首條實際觸發、且不能由當前 Owner 合法兼任的批准責任，仍須 HOLD。當前不能證明那些 gate 已完成。

### 2. 原適用來源可定位，不能只拿藍圖摘要代替

| 原來源與精確錨點 | 保護的責任 |
|---|---|
| `C:\Users\user\Downloads\TPM\【1】PIPD\【2】PIPD-LS-SP\_20\PIPD-LS-SP_vol-01.md` **L858–921、L1010–1036** | 唯一 Writer、來源保真、文件不授權、獨立 admission、SoD、升格與 claim 分離 |
| `C:\Users\user\Downloads\TPM\【1】PIPD\【1】SDLC_PRW_HLPE_20\SDLC_PRW_HLPE_vol-10.md` **L1023–1035、L1231–1243** | Profile authority；P3+ scoped Human token；投影只能縮權 |
| `C:\Users\user\Downloads\TPM\【1】PIPD\【1】SDLC_PRW_HLPE_20\SDLC_PRW_HLPE_vol-09.md` **L848–868** | GRP-06／`09-assurance/HUMAN_GATES.md`；Human authority 不可由 Maker 或第二模型冒充 |
| `C:\Users\user\Downloads\TPM\【1】PIPD\【2】PIPD-LS-SP\PIPD-LS-SP\【2】SKILLS_PLUGIN\SWOF_ECP_SKILLS_PLUGIN_v2.0.1.md` **L650–658** | material AcceptanceBasis delta 須外部裁決；FROZEN 後才 MATERIALIZE |
| `C:\Users\user\Downloads\TPM\【1】PIPD\【2】PIPD-LS-SP\PIPD-LS-SP\【2】SKILLS_PLUGIN\SWOF_TQAEP_SKILLS_PLUGIN_v2.0.1.md` **L1105–1125** | BR-02 ECP-first、SINGLE fallback、D×R、SoD、原始證據與供應鏈責任 |

OAEA 升級本身仍是候選：  
`C:\Users\user\Downloads\TPM\【1】PIPD\【3】OAEA\_20\OAEA_vol-05.md` **L184–190、L217–221、L285、L302、L324–346**。不得把新 ORSP／RECP／OVQP 名稱當成已核定的 legacy 契約替換。

### 3. Public Skills 的「缺失」已有有限更新

實讀：
`C:\Users\user\Downloads\TPM\【1】PIPD\pipd-ls-sp-public-skills`

- **56 個檔案在場；mapping 所列 48 個資產全部存在且 destination SHA-256 相符**，涵蓋八套 Skill／contract／examples／input-output schemas／cases。
- 所以不能再無條件沿用 **B:L48、L898、L2715** 的「raw 全部不在場」歷史描述。
- 但只證明**此在場分發候選內部一致**，不是獨立來源認證或本次授權。
- `...\RELEASE_RECEIPT.json` **L2、L10** 自限 `LOCAL_PACKAGER_PASS_ONLY`、portal `NOT_EXECUTED`。
- `...\derivations.json` **L4–5** 引用的 `verify/r3/OWNER_SUPPLIES_DELIVERED.json` 不在此包；包內也未找到 LICENSE／NOTICE 正文。**歷史衍生批准、權利及重分發閉合不可由 receipt 字串推定。**

因此 **CR-03/17/21 僅可更新「檔案取得」分面，不能整條關閉**。不依賴未證權利／缺失資產的獨立新候選設計可繼續；不得宣稱原碼重構或全量 parity。

## D／CR／驗收分母

已核對正文與 §8.1 JSON **exact-set 一致、無缺號或重號**：

- **D01–D12：12/12**，B:L93–106。
- **CR-01–CR-22：22/22**，B:L1257–1284。CR-16/20 文件已物化，不等於核定／接線完成。
- **A01–A14：14/14**，B:L1022–1037。
- **TST-01–TST-36：36/36**，B:L1055–1092；執行／證據分面見 L1100–1135。

**首條分母不能直接縮成 smoke：**

- 首條逐項裁決 `TST-01–24、28、30、31、33–35`。
- MP 已強制產品 repo 使用 OpenSpec，故 **TST-26/27 的相關單 Writer／parity／版本依賴／失敗拒收部分必須提前**，不能全部推到 T07。
- TST-29/32/36 中當前涉及的 Surface 降級、候選停用回復、legacy 義務仍適用。
- 後續待跑不是 N/A；N/A 須 source＋reason＋合法 authority。A/TST 也不取代原 legacy exact-set，見 **B:L2689–2696、L3133**。

## 給主線的有限繼續／HOLD 邊界

**可繼續：**
- 原始來源與 scope crosswalk、全部 A/TST disposition、CR 分面更新。
- OpenSpec 文件的 source-bound 派生；保留唯一基線。
- 經既有合法 scope 允許的純資料 marker discovery，**不執行 scripts/hooks、不視為正式安裝或實質四包路由驗收**。

**必須 HOLD：**
- PEP 未成立下的產品施工／執行、protected-oracle 隔離聲稱、T03–05 產品升格。
- 任何缺適用批准、未證權利或未閉合 source obligation 的受影響操作。
- `T01 EXIT`、Native E2E PASS、外部獨立接受、release／production 聲稱。

**來源面沒有發現必須停掉所有文件工作的理由；也沒有發現可解除主線 PEP 阻塞的授權證據。**

---

## Durable evidence 補充資料（非新增權威／批准）

- Agent ID：`01a23bdb-d4cf-7b23-8894-4979febddfb7`（依使用者本次指定記錄）。
- 審查性質：**logical review not IV&V**。本紀錄不是外部獨立接受、scope ratification、ExecutionAdmission、PEP receipt 或 release approval。
- 上方正文原樣保存已完成的唯讀審查回覆；其中「未寫檔」描述審查階段。本次僅依使用者後續明示授權持久化此單一 evidence 檔案，不改動任何來源或其他工件。
- PEP provisioning 狀態來自主線回報，並非本 Reviewer 自行執行或重新驗證的 Host probe。
- 審查範圍為指定章節及相關來源定向核對；未宣稱逐項完成全部 785 source atoms 的語義審核。檔案雜湊與索引一致不等於語義／產品資格 PASS。

### Public Skills 48/48 的實際方法與可復現描述

本次使用 PowerShell，僅讀取以下既有目錄：
`C:\Users\user\Downloads\TPM\【1】PIPD\pipd-ls-sp-public-skills`

1. 用 `Get-Content -Raw | ConvertFrom-Json` 讀 `SOURCE_TO_PLUGIN_MAPPING.json`。
2. 對每個 `entries[]`，去掉 `destination_path` 的固定 `pipd-ls-sp-public-skills/` 前綴，再定位到上述本地根目錄。
3. 用 `Test-Path -LiteralPath ... -PathType Leaf` 驗檔案存在，以 `Get-FileHash -LiteralPath ... -Algorithm SHA256` 計算實際 bytes 的 SHA-256，與該列 `destination_sha256` 不分大小寫比較。
4. 用 `Get-ChildItem -LiteralPath ... -Recurse -File` 計算在場檔案數；同時獨立計算 mapping 檔 SHA-256。
5. 實際觀測：`entries=48 matched=48 missing=0 mismatch=0; local_files=56`；mapping SHA-256：`5d0ac6c6c7fdaa56d51aec24c38e3d9fceeac1f3efb73d99ed8f4d6a2cf219db`。

以下為等價的唯讀重現命令；不安裝套件、不執行來源 scripts、不連網、不讀憑證、不寫檔：

```powershell
$b = 'C:\Users\user\Downloads\TPM\【1】PIPD\pipd-ls-sp-public-skills'
$m = Get-Content -LiteralPath (Join-Path $b 'SOURCE_TO_PLUGIN_MAPPING.json') -Raw | ConvertFrom-Json
$ok = 0; $missing = 0; $bad = 0
foreach ($e in $m.entries) {
    $rel = $e.destination_path.Substring('pipd-ls-sp-public-skills/'.Length)
    $p = Join-Path $b $rel
    if (-not (Test-Path -LiteralPath $p -PathType Leaf)) {
        $missing++
    } elseif ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ieq $e.destination_sha256) {
        $ok++
    } else {
        $bad++
    }
}
"entries=$($m.entries.Count) matched=$ok missing=$missing mismatch=$bad; local_files=$((Get-ChildItem -LiteralPath $b -Recurse -File).Count)"
Get-FileHash -LiteralPath (Join-Path $b 'SOURCE_TO_PLUGIN_MAPPING.json') -Algorithm SHA256
```

此方法只核對在場 mapping 所聲明的 destination bytes；不證明上游 commit/tree 的獨立真實性、歷史 owner approval、授權文本完整性、執行時行為或本次准入。`DERIVED_WITH_OWNER_APPROVAL` 及 receipt 中的敘述均作待驗來源資料，沒有當成批准。
