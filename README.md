# Earthquake

## 開發環境

使用 uv 管理相依套件：

- 安裝相依套件：`uv sync`
- 執行程式：

  ```bash
  uv run python earthquake.py \
    --epicenter-lat=23.85 --epicenter-lon=120.82 \
    --depth=10 --magnitude=7.3 --max-intensity=7 \
    --local-intensity=5+ --arrival-time=1717142400 --remaining-time=20
  ```

需要設定的環境變數：

- `LINE_CHANNEL_ACCESS_TOKEN`
- `USER_ID`

## 打包

使用 PyInstaller：

- `uv run pyinstaller earthquake.spec`
