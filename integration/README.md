# From a shop receipt to a restored ledger

MiniMarket sells two loaves at 5.55 each, then refunds one. The remaining sale brings in 5.55 at a cost of 2.00. Budget Manager must restore 9 units, a cash movement of 5.55 and a profit of 3.55.

```mermaid
flowchart LR
  M[MiniMarket] --> A[(Source SQLite)]
  A --> E[Encrypt snapshot]
  E --> S[Temporary test slot]
  S --> D[Reject wrong key then restore]
  D --> B[(Destination SQLite)]
  B --> F[Budget Manager assertions]
```

**Reproduce on Linux** with Python 3.12, GCC and Git in an empty directory. Use a virtual environment.

```sh
git clone --depth 1 https://github.com/omerbenguigui/omerbenguigui
git clone --depth 1 --branch v3.2.0 https://github.com/omerbenguigui/MiniMarket-C-Project
git clone --depth 1 --branch v3.2.0 https://github.com/omerbenguigui/Budget-System
python -m pip install 'cryptography>=46,<51'
for repo in MiniMarket-C-Project Budget-System; do
  gcc -std=c11 -fPIC -shared "$repo/studio/core.c" -o "$repo/studio/retail.so"
done
python omerbenguigui/integration/restore.py
```

The test uses two Python processes, independent databases, different local users, the actual C engines and the real snapshot encryption functions. Transport and online identity are simulated. No emails or internet requests are sent by the test. This checks portability across the two implementations, not live cloud authentication or two physical computers. All sample data is temporary.
