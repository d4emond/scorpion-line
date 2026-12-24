# scorpion_line main board: connections

Two-layer board, 101.6 × 86.4 mm, revision 2. Same connections as the first board, with four M3 mounting holes (MH1 to MH4), four M3 screw holes around the fan (MH5 to MH8), a ground fill on both sides and wider battery tracks.

## Connections

| Net | What it is | Connected pins |
|---|---|---|
| VM | Battery 7.4 V | Driver VM, BATTERY 7.4V, POWER VM |
| VCC | 5 V | Arduino Nano 5V, Driver PWMA, Driver STBY, Driver PWMB, Driver VCC, QTR8 VCC, Mzuun +, Mbaruun +, POWER VCC, BL VCC, L_SENS VCC, R_SENS VCC |
| GND | Ground | Arduino Nano GND, Arduino Nano GND, Driver GND, Driver GND, Driver GND, QTR8 GND, Mzuun -, Mbaruun -, BATTERY GND, POWER GND, BL GND, ESC GND, L_SENS GND, R_SENS GND, Button one side |
| A0 | QTR sensor 1 | Arduino Nano A0, QTR8 1 |
| A1 | QTR sensor 2 | Arduino Nano A1, QTR8 2 |
| A2 | QTR sensor 3 | Arduino Nano A2, QTR8 3 |
| A3 | QTR sensor 4 | Arduino Nano A3, QTR8 4 |
| A4 | QTR sensor 5 | Arduino Nano A4, QTR8 5 |
| A5 | QTR sensor 6 | Arduino Nano A5, QTR8 6 |
| A6 | QTR sensor 7 | Arduino Nano A6, QTR8 7 |
| A7 | QTR sensor 8 | Arduino Nano A7, QTR8 8 |
| AIN1 | Left motor speed (PWM) | Arduino Nano D10, Driver AIN1 |
| AIN2 | Left motor direction | Arduino Nano D7, Driver AIN2 |
| BIN1 | Right motor speed (PWM) | Arduino Nano D9, Driver BIN1 |
| BIN2 | Right motor direction | Arduino Nano D8, Driver BIN2 |
| BUTTON | Button | Button other side, JMP BUTTON |
| D11 | Left sensor (and button through JMP) | Arduino Nano D11, L_SENS D11, JMP D11 |
| D12 | Right sensor | Arduino Nano D12, R_SENS D12 |
| ESC | Fan signal | Arduino Nano D6, ESC D6 |
| LEDON | QTR LEDs on/off | Arduino Nano D13, QTR8 LEDON |
| LM1 | Left motor | Driver AO1, Mzuun AO1 |
| LM2 | Left motor | Driver AO2, Mzuun AO2 |
| L_ENC_A | Left encoder | Arduino Nano D2, Mzuun L_ENC_A |
| L_ENC_B | Left encoder | Arduino Nano D5, Mzuun L_ENC_B |
| RM1 | Right motor | Driver BO2, Mbaruun BO1 |
| RM2 | Right motor | Driver BO1, Mbaruun BO2 |
| RX | Bluetooth | Arduino Nano RX0, BL RX |
| R_ENC_A | Right encoder | Arduino Nano D3, Mbaruun R_ENC_A |
| R_ENC_B | Right encoder | Arduino Nano D4, Mbaruun R_ENC_B |
| TX | Bluetooth | Arduino Nano TX1, BL TX |

No track: Arduino Nano 3V3, Arduino Nano REF, Arduino Nano VIN, Arduino Nano RST, Arduino Nano RST, POWER NC, ESC NC.

## Parts

| Ref | On the board | Part |
|---|---|---|
| U1 | Arduino Nano | Arduino Nano on 2 × 15 pin sockets |
| U23 | Driver | TB6612FNG motor driver module on 2 × 8 pin sockets |
| J1 | QTR8 | QTR-8A sensor bar, 11 pins |
| J2 | R_SENS | 3-pin header, right side sensor |
| J3 | L_SENS | 3-pin header, left side sensor |
| J4 | POWER | 4-pin header, 5 V regulator module |
| J5 | ESC | 3-pin header, fan ESC |
| J6 | BL | 4-pin header, Bluetooth module |
| J7 | JMP | 2-pin jumper, connects the button to D11 |
| S1 | Button | 6 × 6 mm push button |
| J8 | Mbaruun | 2 × 3 pin header, right motor and encoder |
| J9 | Mzuun | 2 × 3 pin header, left motor and encoder |
| J10 | BATTERY | 2-pin battery header, 7.4 V |
| MH1 to MH4 | circles | M3 mounting holes, 3.2 mm, not connected |
| MH5 to MH8 | circles around the fan opening | M3 screws of the fan, 3.2 mm, not connected |

## Check on the real board

- **Two ground connections** under the driver module (driver pin 8 and R_SENS GND) were hidden on the first board and filled in from the pin names. If you still have the first board, check both against GND with a multimeter.
- **Motor and arm screw holes** were measured around the screw heads, so they can be off by about 0.4 mm. Print `print_check_1to1.pdf` at 100 % and lay the board on it before ordering.
- **Right motor outputs are swapped** between the driver and the connector labels: driver BO2 goes to the pin marked BO1, and BO1 to the pin marked BO2. This only changes the direction of rotation.
- **The battery is connected directly.** There is no switch, fuse or reverse-polarity protection on the board.
- POWER pin 1 (square pad) and the middle ESC pin are not connected to anything.
