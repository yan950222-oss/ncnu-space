# 暨大管理學院空間查詢系統

這是一套以 Django 開發的管院教室查詢系統。訪客可以搜尋教室、查看樓層平面圖和 360° 全景。註冊帳號須經管理員審核，管理員可從 Django 後台維護空間資料。

## 功能

| 功能 | 操作方式 |
| --- | --- |
| 訪客查詢 | 在首頁輸入教室編號或名稱，也可搭配樓層篩選。 |
| 教室詳細頁 | 點選查詢結果，查看樓層、容量、管理單位、設備及已填寫的來源。 |
| 樓層平面圖 | 從首頁或教室詳細頁開啟樓層圖，點選標記進入對應教室。 |
| 360° 全景 | 教室有上傳全景照片時，按「載入 360° 全景」，拖曳轉動、用滾輪縮放。 |
| 帳號註冊與審核 | 訪客從前台註冊。管理員在後台把帳號設為「已通過」後，使用者即可登入。 |
| 教室管理 | 管理員使用後台新增、修改和刪除教室，也可以維護樓層圖和 360° 照片。 |

## 技術與開發環境

- Python、Django 5.2.20、SQLite
- Django Templates、HTML、CSS、JavaScript
- Pillow 驗證圖片，Pannellum 顯示全景

## 本機啟動（Windows PowerShell）

在包含 `manage.py` 的專案根目錄執行：

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install "Django==5.2.20" Pillow
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

已經建立虛擬環境或管理員時，可沿用原有設定。執行 `runserver` 後，開啟：

- [空間查詢首頁](http://127.0.0.1:8000/)
- [管理後台](http://127.0.0.1:8000/admin/)

## 後台操作

1. 在 **Floors** 新增或編輯樓層，填寫樓層代號與名稱，例如 `4f`、`4 樓`，並上傳對應的樓層圖。
2. 在 **Rooms** 輸入教室編號，選擇名稱與樓層，填寫容量等基本資料。
3. 圖上 X、Y 以底圖寬、高的百分比表示，填寫 0～100 的整數。X 從左往右，Y 從上往下。重繪版 4 樓圖的管457可填 X `21`、Y `47`。
4. 在教室的「360° 全景照片」欄位上傳等距柱狀投影的 2:1 JPG。網站目前從 CDN 載入 Pannellum，展示全景時請確認瀏覽器能連線。
5. 在 **Accounts** 找到待審核帳號，把審核狀態改成「已通過」並儲存。到前台即可用該帳號測試登入及登出。

## 資料庫與 SQL

本機 SQLite 資料庫位於專案根目錄的 `db.sqlite3`。圖片存於 `media/`，資料庫記錄相對路徑。把原始專案移到另一台電腦時，圖片須另外提供。

課程交付用的 `ncnu-space.sql` 可用以下指令從目前的 SQLite 匯出：

```powershell
.\.venv\Scripts\python.exe export_submission_sql.py
```

匯出內容包含 SQLite 資料表、索引等結構，以及樓層與教室資料。帳號、密碼雜湊、權限設定、後台操作紀錄和登入工作階段的資料列不包含在匯出檔內。這份 SQL 可匯入一個空的 SQLite 資料庫供查看。啟動 Django 請依「本機啟動」使用 `migrate` 建立開發資料庫，再從後台加入資料。

## 展示素材

樓層圖依管院現場樓層導覽牌重繪，比例供教室辨位。若使用外部全景範例，請在頁面標記為「360° 示範照片」，並保留該素材的作者、來源及授權資訊。

## 組員

無組員
