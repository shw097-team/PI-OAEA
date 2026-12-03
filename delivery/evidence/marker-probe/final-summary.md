# T02 marker probe — FINAL / STOPPED / HOLD

日期：2026-12-03 (Asia/Taipei)。Agent id：01a23bdb-d4cf-7b23-8894-4979febddfb7。
logical review not IV&V。本紀錄只收斂既有觀測，不新建權威、批准、admission 或產品 qualification。

W：C:\Projects\Agent_Workspace\PI-OAEA_Workspace
Junction actual target：C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace

依使用者指示結束 probe：不再猜格式、修 catalog、重試 CLI/install/backend/network，不追加 fresh-session、trigger、model invocation 或 Pilot。此次收斂只新增 evidence\marker-probe 下四個檔案：package-hashes.json、observed-readback.json、receipt-hashes.json、final-summary.md；既有 packages/catalog/profile/source-review 未修改。

## Final statuses

| 層級 | 實際觀測 | 狀態 |
|---|---|---|
| 四包靜態檔案 | 每包4檔、version 0.0.1、唯一 marker、相對 references/marker.md；無 scripts/hooks/MCP/apps 實作 | MATERIALIZED_STATIC_ONLY，不是T04產品包 |
| Marketplace metadata registration | source:null 的 add exit 0 / alreadyAdded:false；source:42 的 add exit 0 / alreadyAdded:true | OBSERVED；不證明 source 語義 |
| Marketplace list | exit 0，列出 pi-oaea-t02-marker-probe 與本機 root | OBSERVED |
| Plugin metadata discovery/list | exit 0，installed:[]，available:[] | 四包 discovery NOT_PROVEN |
| probe-pi-maker install | exit 1，plugin not found in marketplace | FAILED_NOT_FOUND |
| 其他三包 install | 未嘗試 | NOT_ATTEMPTED |
| fresh-session loaded | 未測 | NOT_PROVEN |
| trigger | 未測 | NOT_PROVEN |
| model/Pilot/產品與獨立確證 | 未執行 | NOT_PROVEN；不授予後續gate通過 |

**HOLD：靜態存在、marketplace metadata 註冊/list 不等於 plugin discovery/install，更不等於 fresh-session loaded/trigger。** 本 probe 未觀測 backend/network-required error；install 實際錯誤是 plugin not found。主線回報的 PEP provisioning service unavailable 是另一條證據，不可混成本 probe 的 failure，也不解除產品T03–05 gate。

## Preserved catalog / receipts

Catalog：C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\marker-probe\.agents\plugins\marketplace.json
SHA-256：5d7709102cd5c3d6d89ce178bb8bd93a218ac5284b13b8cac692c330d5029d27

目前僅一條 diagnostic entry：name=probe-pi-maker，source=42；marketplace name=pi-oaea-t02-marker-probe。這是 parser-negative input，不是四包可用 catalog；接受 null/numeric source 不證明 source 解析或安裝有效。原狀保留，不修復。
09–14 parser receipts 與各 catalog input、15/null、16/42 接受結果均保留；17–19 未執行。00-launch-failure、16a-shell-parse-failure 保留，非成功 CLI 測試。

Installed executable：C:\Users\user\AppData\Roaming\npm\codex.ps1；version receipt：codex-cli 0.164.0。Installed root/plugin/marketplace/add/list help 已保存。
原始 cmd/exit：各 .command.json；原始 output：同名 .output.txt。此次僅讀回，未重跑。

| Command receipt | Exit |
|---|---:|
| 01-version.command.json | 0 |
| 02-help.command.json | 0 |
| 03-plugin-help.command.json | 0 |
| 04-marketplace-help.command.json | 0 |
| 05-marketplace-add-help.command.json | 0 |
| 06-marketplace-list-help.command.json | 0 |
| 07-plugin-list-help.command.json | 0 |
| 08-plugin-add-help.command.json | 0 |
| 09-marketplace-add-initial.command.json | 1 |
| 10-marketplace-add-empty.command.json | 1 |
| 11-marketplace-add-name.command.json | 1 |
| 12-marketplace-add.command.json | 1 |
| 13-marketplace-add.command.json | 1 |
| 14-marketplace-add.command.json | 1 |
| 15-marketplace-add.command.json | 0 |
| 16-marketplace-add.command.json | 0 |
| 20-marketplace-list.command.json | 0 |
| 21-plugin-list.command.json | 0 |
| 22-plugin-add.command.json | 1 |

末次觀測命令（僅記錄，未再次執行）：

    codex --no-daemon plugin marketplace list --json
    codex --no-daemon plugin list --marketplace pi-oaea-t02-marker-probe --available --json
    codex --no-daemon plugin add probe-pi-maker@pi-oaea-t02-marker-probe --json

22-plugin-add.output.txt 實際錯誤：Error: plugin `probe-pi-maker` was not found in marketplace `pi-oaea-t02-marker-probe`。

## Packages / hashes

根目錄：C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\marker-probe

| Package | Tree SHA-256 |
|---|---|
| probe-pi-maker | c63a0a0a3a88e225be3db6873b5b83070ee182953e4eebc3f440a12b5f1eeb01 |
| probe-pi-reviewer | 9cc24a7c67e1526f2d09636cf62312a0f2e40287d766f0e19308eaa7e73ee8b8 |
| probe-oaea-maker | 8a44b4391b5be4cfd6f8dc7b03688774260c5384117b4e587c3d2ba5d2ab4f9e |
| probe-oaea-reviewer | 8781c142ca25d715f2cd858372c7d68fa0d7bd87fbfeb8181c4ddded36448a9e |

每包四檔：plugin.json、.codex-plugin/plugin.json、skills/<package-name>/SKILL.md、skills/<package-name>/references/marker.md。完整16檔 bytes/SHA-256 保存於 package-hashes.json。
Tree digest：StringComparer.Ordinal 排序 forward-slash 相對路徑；逐檔串接 relative/path + TAB + lowercase file SHA-256 + LF；無BOM UTF-8編碼後 SHA-256。這是自訂可復現 tree digest，非ZIP hash或官方plugin identifier。

## Scope / actual readback / limits

既有 marketplace receipts 使用 W-local CODEX_HOME=C:\Projects\Agent_Workspace\PI-OAEA_Workspace\.local\marker-profile、--no-daemon。前序執行紀錄稱 TEMP/TMP 指向 profile\tmp、未搬 credentials、僅移除 API-key process env names（不輸出值），並用 localhost discard proxies；本次收斂沒有讀 credentials 或重做該操作。Proxy 不構成 OS firewall/零網路證明；無封包審計。

Profile 實際讀回僅有：

    .tmp/
    .tmp/marketplaces/
    tmp/
    tmp/arg0-windows/
    config.toml

Config actual raw（亦存於 observed-readback.json）：

[marketplaces.pi-oaea-t02-marker-probe]
source_type = "local"
source = '\\?\C:\Users\user\Documents\Codex\2026-12-03\pi-oaea-codex-main-agent-c\work\PI-OAEA_Workspace\.local\marker-probe'


Profile config SHA-256：c9f397c1e72a2e7d38acbe5e1269d6fbb47c56297808e12397178a4a6b93988a
未觀測 profile 下 auth/install/cache 檔案或 reparse target；未觀測越界/global 寫入。**未做完整 global before/after filesystem audit，因此不能宣稱已證明零 global 寫入。** 此次僅寫四個 evidence 檔，無 Codex、網路、auth、全域服務設定或痕跡清理。

收斂命令曾有兩次本地失敗：首次 PowerShell 解析錯誤（empty pipe element），整段未執行；第二次 case-insensitive variable collision 導致 config path 錯誤，於 hash 階段、寫檔之前停止。均未執行 Codex 或修改 fixtures；細節存 observed-readback.json。

## Durable inventory

- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\marker-probe\package-hashes.json — SHA-256 68723f12f683fb8fe190e74c2ec241aa96f304a79247663d1b98df310fca025d
- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\marker-probe\observed-readback.json — SHA-256 c54c59770cb2db4c9eb721211e8bc7ebeaf1b4f9e2ae6ebb5d4b841185da20ba
- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\marker-probe\receipt-hashes.json — SHA-256 46bcb6c4f7fd5cdd193a379421da165080cb417f51a952a79aabf698ee7abd39
- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\marker-probe\final-summary.md — 本文件；self-hash 最終讀回另行回傳，不寫入自身。
- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\marker-probe\creator-sources.json — 既有 Creator source locators/hashes，非批准。
- C:\Projects\Agent_Workspace\PI-OAEA_Workspace\evidence\source-review.md — 未修改；SHA-256 17bdeaa7193b26943b06dd75f0ce6eec59bf44c3b9884355a413db273e2fd0a1

receipt-hashes.json 包含建立時所有 evidence（含既有 receipts/catalog input/creator-sources/packages metadata，以及 package-hashes/observed-readback），排除自身與final-summary避免循環。

**Probe ended; ready for mainline export freeze. No further retry or claim escalation.**
