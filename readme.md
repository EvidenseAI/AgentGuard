# 🛡️ AgentGuard  
### **Non-intrusive observability & self-correction for LLM agents**  
*Catch mistakes before users do. Fix them automatically. Sleep soundly.*

[![PyPI version](https://img.shields.io/pypi/v/agentguard.svg)](https://pypi.org/project/agentguard/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)]()

---

## 🔥 Why AgentGuard?

You shipped an LLM agent that:
- Books meetings ✅  
- Processes refunds ✅  
- Writes code ✅  

But now you’re terrified it will:
- Give a 90% discount 💸  
- Leak PII in an email 🚨  
- Cost $10k in one night 💥  

**AgentGuard is your safety net.**  
It watches your agents in production, catches policy violations **as they happen**, and **auto-fixes** them — **without slowing down or breaking your code**.

> ✨ **Zero code changes. Zero latency. Full control.**

---

## 🚀 Get Started in 30 Seconds

### 1. Install
```bash
pip install agentguard
```

### 2. Initialize (at the top of your script)

```
# your_agent.py
import agentguard
agentguard.init(api_key="sk-...")  # Get key at https://app.evidense.ai

# Rest of your code — NO CHANGES NEEDED
from langchain.agents import create_openai_tools_agent
agent = create_openai_tools_agent(...)
result = agent.invoke({"input": "Refund $200"})

```

✅ That’s it. Full telemetry auto-emitted to your AgentGuard dashboard.

---

🧠 Key Features
🔍 Real-Time Observability
See exactly what your agent saw, thought, and did
Replay any session with one click
Export for compliance (SOC 2, GDPR)
🛠️ Auto-Correction (Not Blocking)
Instead of crashing, AgentGuard:
Injects guidance into agent memory (“Offer $50 credit”)
Triggers compensation workflows (email, coupon)
Escalates to humans only when critical
📉 Cost & ROI Dashboard
“This agent cost $1,200 — saved 32 engineer-hours. ROI: +210%.”
🛡️ Policy-as-Code



-----

🔐 Security & Privacy
PII redaction: On by default (emails, phones, SSNs)
Data isolation: Your data never leaves your tenant
Encryption: TLS 1.3 + AES-256 at rest
Compliance: SOC 2, GDPR-ready


----

🤝 Contributing
We ❤️ contributors!

Found a framework we don’t support? Open an issue
Want to add a provider? PRs welcome!


📜 License
Apache 2.0 © Evidense AI Inc.

Email - toankyt@gmail.com