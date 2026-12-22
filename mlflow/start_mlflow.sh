cd "$(dirname "$0")" || exit 1

mlflow server \
    --backend-store-uri sqlite:///mlruns.db \
    --serve-artifacts \
    --artifacts-destination ./mlartifacts \
    --host 127.0.0.1 \
    --port 5000