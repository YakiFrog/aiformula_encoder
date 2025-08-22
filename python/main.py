

#!/usr/bin/env python3
"""シンプルなシリアル受信プリンタ

使い方:
  python3 python/main.py <PORT>

例:
  python3 python/main.py /dev/cu.usbmodem101

ボーレートは 115200 固定で、シリアルから受け取った行をそのまま標準出力に出します。
"""

import sys
import time

try:
	import serial
except Exception:
	print("pyserial が見つかりません。pip install -r python/requirements.txt を実行してください。")
	sys.exit(1)


def main():
	if len(sys.argv) != 2:
		print("Usage: python3 python/main.py <PORT>")
		sys.exit(1)

	port = sys.argv[1]
	baud = 115200
	print(f"Opening {port} at {baud}bps. Ctrl-C to exit.")

	try:
		with serial.Serial(port, baudrate=baud, timeout=1) as ser:
			time.sleep(0.1)
			while True:
				try:
					line = ser.readline()
					if not line:
						continue
					try:
						print(line.decode('utf-8', errors='replace').rstrip('\r\n'))
					except Exception:
						print(line)
				except KeyboardInterrupt:
					print('\nExiting.')
					break
				except Exception as e:
					print('Read error:', e)
					break
	except serial.SerialException as e:
		print('Serial error:', e)


if __name__ == '__main__':
	main()
