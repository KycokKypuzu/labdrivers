# LabDrivers

Python library for controlling laboratory and test instruments via SCPI and PyVISA.

The project provides a clean object-oriented API for working with optical measurement equipment such as Optical Spectrum Analyzers (OSA), Power Meters, Optical Attenuators and other SCPI-compatible instruments.

> **Current status**
>
> The project is under active development.
>
> Currently supported instrument:
>
> - Anritsu MS9740A Optical Spectrum Analyzer

---

## Features

- Clean Python API
- SCPI command abstraction
- PyVISA communication
- TCP/IP, GPIB and Serial interfaces
- Object-oriented architecture
- Type hints
- Unit tests
- Easy to extend with new instruments

---

## Installation

```bash
pip install -e .
```

or

```bash
git clone https://github.com/your_username/labdrivers.git

cd labdrivers

pip install -e .
```

---

## Requirements

- Python 3.10+
- PyVISA
- VISA backend (NI-VISA or pyvisa-py)

---

## Quick Start

```python
from labdrivers.anritsu import AnritsuMS9740A

osa = AnritsuMS9740A(
    "TCPIP::192.168.21.181::INSTR"
)

osa.initialize()

print(osa.identify())

osa.set_wl_start(1528)
osa.set_wl_stop(1564)

spectrum = osa.get_spectrum(single_sweep=True)

print(spectrum.wavelengths)
print(spectrum.powers)

osa.disconnect()
```

---

## Project Structure

```
labdrivers/

├── src/
│   └── labdrivers/
│       ├── connection.py
│       ├── instrument.py
│       ├── models.py
│       ├── exceptions.py
│       │
│       └── anritsu/
│           ├── commands.py
│           └── driver.py
│
├── tests/
├── examples/
└── README.md
```

---

## Supported Instruments

| Vendor | Instrument | Status |
|---------|------------|--------|
| Anritsu | MS9740A Optical Spectrum Analyzer | ✅ |

More instruments will be added in future releases.

---

## Testing

Run all tests

```bash
pytest
```

Run with coverage

```bash
pytest --cov=labdrivers
```

---

## License

This project is licensed under the MIT License.