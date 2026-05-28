# 📄 PDF 合併工具

> 使用 Python + Tkinter 製作的 PDF 合併工具
> 提供資料夾批次合併、多資料夾整理、自訂 PDF 合併等功能

---

## 📌 專案預覽

### 🔹 模式選擇畫面

<img src="images/00_main.png" width="250">

### 🔹 合併單一資料夾 PDF

<img src="images/01_modeA.png" width="400">

### 🔹 子資料夾批次合併

<img src="images/02_modeB.png" width="400">

### 🔹 手動選擇 PDF 合併

<img src="images/03_modeC.png" width="400">

### 🔹 合併進度顯示

<img src="images/04_combine_loding.png" width="300">

### 🔹 合併完成畫面

<img src="images/05_A1_onefiles_com_OK.png" width="300">

---

# ✨ 專案特色

## 🎯 解決問題

傳統 PDF 合併流程容易發生：

* 需要逐個手動整理 PDF
* 大量檔案合併效率低
* 多資料夾文件整理麻煩
* 合併進度不易確認

本工具將 PDF 合併流程自動化。

---

## ⚙️ 核心功能

### 📄 資料夾 PDF 合併

* 自動讀取資料夾內所有 PDF
* 依檔名排序後合併
* 自動輸出合併結果

### 📂 子資料夾批次合併

* 自動掃描所有子資料夾
* 每個子資料夾各自輸出 PDF
* 適合大量文件整理

### 🧩 自訂 PDF 合併

* 手動選擇多個 PDF
* 可自由控制合併內容
* 支援自訂輸出檔名

### 📊 處理進度顯示

* 顯示目前處理狀態
* ProgressBar 即時更新

---

# 🧠 技術亮點

### 🔹 GUI 桌面工具設計

使用：

* Tkinter
* Toplevel
* Progressbar

建立桌面操作介面。

### 🔹 PDF 合併處理

使用 `PyPDF2`

完成：

* PDF 讀取
* PDF 合併
* PDF 輸出

### 🔹 批次檔案處理邏輯

支援：

* 自動掃描資料夾
* 子資料夾遍歷
* PDF 排序與整合

---

## 🏗 技術架構

```text
User
  ↓
Tkinter GUI
  ↓
PDF Merge Logic
  ↓
PyPDF2
  ↓
Output PDF Files
```

---

## 🛠️ AI 協作開發說明

本專案採 AI 協作開發流程，透過 AI 工具協助：

* GUI 流程整理
* 程式邏輯優化
* 錯誤處理建議
* 技術文件整理

最終功能實作、測試與整合皆由本人確認與調整。

---

# 🚀 執行方式

### 🔹執行環境

* Python 3.12
* 作業系統：Windows 10
* GUI：Tkinter

---

### 🔹安裝套件

```bash
pip install PyPDF2
```

---

### 🔹執行程式

```bash
python main.py
```

---

# 📦 EXE 打包部署

本專案使用 PyInstaller 打包為 Windows 可執行檔。

### 🔹PyInstaller 安裝

```bash
pip install pyinstaller
```

### 🔹打包指令

```bash
pyinstaller -F -w main.py
```

---

## 👨‍💻 專案說明

此作品展示以下能力：

* Python GUI 桌面工具開發
* PDF 檔案讀取與合併處理
* 批次檔案操作流程設計
* Tkinter GUI 互動設計
* ProgressBar 進度顯示實作
* 錯誤處理與狀態提示設計
* 多模式功能流程設計
* 模組化程式邏輯拆分

---
