![Omer Benguigui · Computer Science Student | Cybersecurity & Software Development](https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/cover.svg?v=3)

I study computer science at **Holon Institute of Technology (HIT)** and live in Ashdod, Israel. I built [CyberWatch](https://github.com/omerbenguigui/CyberWatch) to practice deciding when a security alert warrants escalation and documenting the evidence behind each decision.

I’m looking for a **student or junior role in cybersecurity, SOC analysis, networking or software development**.

[![Portfolio](https://img.shields.io/badge/Portfolio-00695e?style=flat-square)](https://omerbenguigui.github.io/omerbenguigui/portfolio/) [![Public CV](https://img.shields.io/badge/CV-PDF-163344?style=flat-square)](https://omerbenguigui.github.io/omerbenguigui/portfolio/Omer-Benguigui.pdf) [![LinkedIn](https://img.shields.io/badge/LinkedIn-1666A1?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/omer-benguigui-04296835a/) [![Email](https://img.shields.io/badge/Email-163344?style=flat-square&logo=gmail&logoColor=white)](mailto:omerbenguigui16@gmail.com)

**Programming** · C, C++ and Python  
**Data** · SQL  
**Focus** · Cybersecurity, networking and software development

**Try in your browser** · [Investigate an alert](https://cyberwatch-omer.impressiveoak17.chatgpt.site/#investigations) · [Explore system monitoring](https://cyberwatch-omer.impressiveoak17.chatgpt.site/#monitoring) · [Play Code Breaker](https://omerbenguigui.github.io/omerbenguigui/portfolio/play/index.html) · [תיק עבודות בעברית](https://omerbenguigui.github.io/omerbenguigui/portfolio/he.html)

## Security and networking

### [CyberWatch](https://github.com/omerbenguigui/CyberWatch)

**Python · C++20 · JavaScript · SQL**

[Open the live SOC lab](https://cyberwatch-omer.impressiveoak17.chatgpt.site/) or [review my ten investigations](https://cyberwatch-omer.impressiveoak17.chatgpt.site/#investigations). I replayed 43 synthetic events through the Python detector and documented what it caught, two false alarms and one missed incident.

[System monitoring](https://cyberwatch-omer.impressiveoak17.chatgpt.site/#monitoring) uses simulated data in the browser demo. In the [local setup](https://github.com/omerbenguigui/CyberWatch/tree/main/PulseLog), Node.js reads CPU, memory and disk usage, and C++20 threads count log levels across up to 16 files.

[Watch 4:16](https://omerbenguigui.github.io/omerbenguigui/portfolio/cyberwatch.html) · [Detection rules](https://github.com/omerbenguigui/CyberWatch/blob/main/app/detection.py) · [Tests](https://github.com/omerbenguigui/CyberWatch/actions) · [Lab guide](https://github.com/omerbenguigui/CyberWatch#readme)

<a href="https://omerbenguigui.github.io/omerbenguigui/portfolio/cyberwatch.html"><img width="800" src="https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/previews/CyberWatch.png?v=full256" alt="Watch the CyberWatch walkthrough"/></a>

### [Client-server chat](https://github.com/omerbenguigui/Python-Client-Server-Chat)

**Python · TCP · TLS · SQL**

Exchange private and group messages from a desktop or terminal client. I gave each connection a bounded send queue so one slow client cannot stall the room.

[Watch 2:36](https://omerbenguigui.github.io/omerbenguigui/portfolio/chat.html) · [Connection handling](https://github.com/omerbenguigui/Python-Client-Server-Chat/blob/main/connection.py) · [Tests](https://github.com/omerbenguigui/Python-Client-Server-Chat/actions)

<a href="https://omerbenguigui.github.io/omerbenguigui/portfolio/chat.html"><img width="800" src="https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/previews/Python-Client-Server-Chat.png?v=full156" alt="Watch the Client-server chat walkthrough"/></a>

## Business applications

MiniMarket and Budget Manager run independently. Open the same local business in both to follow a sale from checkout to the ledger, including the effect of a partial refund on profit.

### [MiniMarket](https://github.com/omerbenguigui/MiniMarket-C-Project)

**C11 · Python · JavaScript · SQL**

Scan a basket, apply discounts and return a single item. The C engine allocates partial refunds in cents so the final refund matches the original charge.

[Watch 2:44](https://omerbenguigui.github.io/omerbenguigui/portfolio/minimarket.html) · [Pricing engine](https://github.com/omerbenguigui/MiniMarket-C-Project/blob/main/studio/core.c) · [Tests](https://github.com/omerbenguigui/MiniMarket-C-Project/actions) · [Windows](https://github.com/omerbenguigui/MiniMarket-C-Project/releases/latest)

<a href="https://omerbenguigui.github.io/omerbenguigui/portfolio/minimarket.html"><img width="800" src="https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/previews/MiniMarket-C-Project.png?v=full164" alt="Watch the MiniMarket walkthrough"/></a>

### [Budget Manager](https://github.com/omerbenguigui/Budget-System)

**C11 · Python · SQL**

Follow a receipt through sales, cost of goods and restocking. Version checks prevent a stale window from overwriting new entries. Owners can transfer encrypted snapshots between computers.

[Watch 2:52](https://omerbenguigui.github.io/omerbenguigui/portfolio/budget.html) · [Data and permissions](https://github.com/omerbenguigui/Budget-System/blob/main/studio/service.py) · [Tests](https://github.com/omerbenguigui/Budget-System/actions) · [Windows](https://github.com/omerbenguigui/Budget-System/releases/latest)

<a href="https://omerbenguigui.github.io/omerbenguigui/portfolio/budget.html"><img width="800" src="https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/previews/Budget-System.png?v=full172" alt="Watch the Budget Manager walkthrough"/></a>

**Try the integration** · [Encrypted restore demo](https://github.com/omerbenguigui/omerbenguigui/tree/main/integration) · [Two-window guide](https://github.com/omerbenguigui/Budget-System/blob/main/studio/README.md#two-windows-one-business) · [Refund and access tests](https://github.com/omerbenguigui/MiniMarket-C-Project/blob/main/studio/test_studio.py)

## Algorithms in C

### [Code Breaker](https://github.com/omerbenguigui/CodeBreaker-Game)

**C11 · WebAssembly · MSVC · GCC · GitHub Actions**

Play in English or Hebrew on a phone or PC. The browser runs the C engine through WebAssembly and shares solo progress with the Windows game. The solver uses each round of feedback to eliminate inconsistent candidates from a search space of up to 151,200 codes.

[Play now](https://omerbenguigui.github.io/omerbenguigui/portfolio/play/index.html) · [Watch 1:42](https://omerbenguigui.github.io/omerbenguigui/portfolio/codebreaker.html) · [Solver](https://github.com/omerbenguigui/CodeBreaker-Game/blob/main/game.c) · [Tests](https://github.com/omerbenguigui/CodeBreaker-Game/actions) · [Windows](https://github.com/omerbenguigui/CodeBreaker-Game/releases/latest)

<a href="https://omerbenguigui.github.io/omerbenguigui/portfolio/codebreaker.html"><img width="800" src="https://raw.githubusercontent.com/omerbenguigui/omerbenguigui/main/previews/CodeBreaker-Game.png?v=full102" alt="Watch the Code Breaker walkthrough"/></a>
