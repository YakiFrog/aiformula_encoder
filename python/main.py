#!/usr/bin/env python3
"""シンプルなシリアル受信プリンタ
使い方:
python3 python/main.py 
ボーレートは 115200 固定で、シリアルから受け取った行をそのまま標準出力に出します。
"""

import sys
import time

try:
	import serial
except Exception:
	print("pyserial が見つかりません。pip install -r python/requirements.txt を実行してください。")
	sys.exit(1)

DEFAULT_PORT = '/dev/cu.usbmodem101'
BAUD = 115200

def main():
	port = DEFAULT_PORT
	print(f"Opening {port} at {BAUD}bps. Ctrl-C to exit.")

	try:
		with serial.Serial(port, baudrate=BAUD, timeout=1) as ser:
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
