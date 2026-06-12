# Auto-Rollcall-CYUT-TronClass

**朝陽科技大學 TronClass 全自動點名工具**

登入你的朝陽帳號後，程式會在上課時段自動盯著課程，一偵測到點名就替你完成簽到——你不用一直盯著手機，也不用手忙腳亂找點名碼。

> ⚠️ 請只在你自己有權限、且符合學校與課程規範的情況下使用。  
> **不要把填好帳密的 `config.yaml`、cookie、`state/`、`log/` 傳給任何人。**

---

## 支援的點名類型

| 類型 | 狀態 | 說明 |
|------|------|------|
| 數字點名 | ✅ 完整自動 | 偵測到點名碼後全自動簽到，零操作 |
| 雷達點名 | ✅ 完整自動 | 自動定位簽到，不需要你開地圖或對座標 |
| QR Code 點名 | ⚠️ 剪貼簿輔助 | 設定教師帳號後可全自動；否則需手動貼上 QR 內容 |

> 程式偵測到點名後，會先確認一定比例的同學已簽到，才會幫你送出——避免老師手滑誤開又馬上關掉的「假點名」也把你簽進去。

---

## 安裝與啟動

### 需求

- Python 3.10 以上（[下載 Python](https://www.python.org/downloads/)，安裝時記得勾選 **Add Python to PATH**）
- Windows / macOS / Linux 皆可

### 步驟

**1. 下載專案**

```bash
git clone https://github.com/你的帳號/auto-rollcall-cyut-tronclass.git
cd auto-rollcall-cyut-tronclass
```

或直接從 Releases 下載 zip 解壓縮。

**2. 安裝套件**（只需做一次）

```bash
pip install -r requirements.txt
```

**3. 建立設定檔**

複製範本並改名：

```bash
copy config.yaml.cyut-example config.yaml   # Windows
# cp config.yaml.cyut-example config.yaml   # macOS/Linux
```

用記事本打開 `config.yaml`，填入你的帳號密碼：

```
now:s11234567

account
  user:s11234567
  passwd:你的校園密碼
  school:CYUT
```

**4. 啟動**

```bash
python -m troCYUT.tron
```

啟動後直接進入監控。**按任意鍵**可用記事本開啟設定檔，存檔後自動重新載入，不需要重啟程式。

---

## 設定檔說明

### 帳號格式

| 身份 | 格式 | 範例 |
|------|------|------|
| 學生 | `s` + 學號 | `s11234567` |
| 教職員 | `t` + 員編 | `t1234` |

密碼與你登入朝陽校務系統、電子郵件的密碼相同（CAS 統一帳號）。

### `config.yaml` 完整範例

```
now:s11234567

account
  user:s11234567
  passwd:你的密碼
  school:CYUT

# 多帳號：繼續往下加 account 區塊
# account
#   user:s22222222
#   passwd:密碼B
#   school:CYUT

# 教師輔助 QR（助教或老師才需要填）
# teacher
#   user:t1234
#   passwd:教師密碼
#   school:CYUT
#   course:

# 監控時段（不填則全天監控）
# operating
#   Mon:08:00-22:00
#   Tue:08:00-22:00
#   Wed:08:00-22:00
#   Thu:08:00-22:00
#   Fri:08:00-22:00
```

`school` 支援以下所有寫法（等價）：`CYUT`、`cyut`、`朝陽`、`朝陽科技大學`、`chaoyang`

---

## 常用指令

```bash
# 啟動監控（互動模式）
python -m troCYUT.tron

# 背景 / 排程模式（不監聽鍵盤，適合工作排程器）
python -m troCYUT.tron run --no-input

# 檢查設定是否正確
python -m troCYUT.tron config doctor

# 查看目前讀到的設定
python -m troCYUT.tron config show

# 手動送出一筆 QR 點名碼
python -m troCYUT.tron qr submit

# 切換帳號
python -m troCYUT.tron account switch
```

---

## 建立 .bat 捷徑（Windows 快速啟動）

在專案資料夾建立 `啟動點名.bat`，內容：

```bat
@echo off
cd /d %~dp0
python -m troCYUT.tron
pause
```

之後直接雙擊這個檔案就能啟動，不用每次手動輸入指令。

---

## 常見問題

**Q: 登入失敗**  
A: 確認帳號加了 `s`（如 `s11234567`），密碼是 CAS 統一帳號密碼，不是其他密碼。  

**Q: `config doctor` 警告 provider 不支援**  
A: 確認設定檔裡是 `school:CYUT`，不是 `school:THU`。

**Q: 雷達點名失敗**  
A: 確認你人在教室內。若持續失敗，在 `config.advanced.yaml` 加入：  
```yaml
radar:
  strategy: global_wgs84
```

**Q: 沒有教師帳號，QR 怎麼辦**  
A: 程式會提示你手動貼上 QR code 的文字內容（用手機掃描後複製 URL）。  
安裝 `pip install -e .[qr-image]` 後可支援剪貼簿自動讀取截圖。

---

## 授權

本專案基於 [auto-rollcall-thu-tronclass](https://github.com/hot-YUser/auto-rollcall-thu-tronclass) 修改，授權為 **AGPL-3.0-or-later**。

