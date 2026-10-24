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

參數會以 LINE 訊息依重要性排列：所在地震度與剩餘秒數置頂，接著提供
Google 地圖震央連結、座標、深度、規模、最大震度與台灣時間的預計抵達時間。
震央連結使用 Google Maps URLs 的 `api=1` 格式，不需要 API 金鑰。

需要設定的環境變數：

- `LINE_CHANNEL_ACCESS_TOKEN`
- `USER_ID`

## 打包

使用 PyInstaller：

- `uv run pyinstaller earthquake.spec`
