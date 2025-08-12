# Streamlit + PyInstaller ビルドサンプル

## 概要

Streamlitをローカルで実行可能なアプリとして配布するため、PyInstallerでビルドするサンプル。  
ビルドはWindows/Mac用に、GitHub Actionsで実行する。

## ローカルでの実行方法

### 前提条件

- [uv](https://github.com/astral-sh/uv)

### インストール
```bash
uv sync --locked --all-extras --dev
```

### アプリケーションのローカル実行
```bash
uv run streamlit run app.py
```

### アプリのビルド＠Mac
```bash
uv run streamlit-desktop-app build app.py \
  --name "app" \
  --pyinstaller-options \
    --clean \
    --onefile \
    --windowed \
    --add-data ".env:." \
    --collect-all dotenv
```