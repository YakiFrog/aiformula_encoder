XIAOESP32S3 のシリアル受信スクリプト

準備:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt

使い方:
  - 利用可能なポートを表示: python3 main.py --list
  - ポートを指定して起動: python3 main.py --port /dev/tty.SOMETHING --baud 115200
  - ポート未指定で候補が1つのときは自動接続します。

注意:
  macOS ではデバイス名が /dev/tty.* や /dev/cu.* になります。
  もし接続できない場合はボーレートやUSBドライバ(CP210x, CH340等)を確認してください。
