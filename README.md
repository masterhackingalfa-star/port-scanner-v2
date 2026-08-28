# Simple Port Scanner (v2.0)

A lightweight Python tool for testing individual network ports using socket connections. Developed as part of a multi-stage port scanner development learning path.

## Features (v2.0)
- Single-port checking for specified targets.
- Supports **TCP connection scanning** using `connect_ex()`.
- Supports basic **UDP probing** with packet handling (`sendto` / `recvfrom`).
- Resource management with automated socket closing (`close()`).

## Requirements
- Python 3.x
- Standard Python libraries (no external installation required):
  - `socket`

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/masterhackingalfa-star/port-scanner-v2.git](https://github.com/masterhackingalfa-star/port-scanner-v2.git)
   cd port-scanner-v2