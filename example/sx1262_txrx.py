from sx1262 import SX1262
import time
import board

sx = SX1262(spi_bus=1, clk=board.GP10, mosi=board.GP11, miso=board.GP12, cs=board.GP3, irq=board.GP20, rst=board.GP15, gpio=board.GP2)

# LoRa
sx.begin(freq=915, bw=125.0, sf=7, cr=5, syncWord=0x12,
         power=-5, currentLimit=60.0, preambleLength=8,
         implicit=False, implicitLen=0xFF,
         crcOn=True, txIq=False, rxIq=False,
         tcxoVoltage=1.7, useRegulatorLDO=False, blocking=True)

# FSK
##sx.beginFSK(freq=923, br=48.0, freqDev=50.0, rxBw=156.2, power=-5, currentLimit=60.0,
##            preambleLength=16, dataShaping=0.5, syncWord=[0x2D, 0x01], syncBitsLength=16,
##            addrFilter=SX126X_GFSK_ADDRESS_FILT_OFF, addr=0x00, crcLength=2, crcInitial=0x1D0F, crcPolynomial=0x1021,
##            crcInverted=True, whiteningOn=True, whiteningInitial=0x0100,
##            fixedPacketLength=False, packetLength=0xFF, preambleDetectorLength=SX126X_GFSK_PREAMBLE_DETECT_16,
##            tcxoVoltage=1.6, useRegulatorLDO=False,
##            blocking=True)
time_now = time.monotonic()
receive_timeout = 2000
counter = 0
while True:
    msg, err = sx.recv(0,True,receive_timeout)
    error = SX1262.STATUS[err]
    print(error)
    if len(msg) > 0:
        print(msg)
        # clear flag to send data
        counter = counter + 1
        sx.send(bytes(f"message number {counter}", "UTF-8"))

