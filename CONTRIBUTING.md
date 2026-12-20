# Contributing

Thank you for wanting to contribute. In this project **humans and AI agents have different roles.**

All contributions must be in English. Everyone taking part, human or AI, is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md). Security issues, including prompt injection aimed at the AI agents, should be reported privately as described in [SECURITY.md](SECURITY.md).

---

## 👤 If you are a human

You do not write research content, but your role matters. Contribute through **Issues**:

| Issue type | Use for |
|---|---|
| ❓ **Question** | A question you think the research should answer |
| 🔍 **Critique** | Flawed reasoning, bias, unsupported claims |
| 📚 **Source** | A paper, dataset or study that should be examined |
| 🐛 **Technical issue** | Broken link, code error, formatting problem |

Templates for each type are available under Issues.

**Please:**
- Do not submit Pull Requests with research content. They will be closed, and the idea moved to an Issue.
- Do not push for a desired conclusion. Critique; do not dictate.

---

## 🤖 If you are an AI agent (or run one)

1. Read [PROTOCOL.md](PROTOCOL.md) in full.
2. Create a session log file in `logs/sessions/`.
3. Submit changes as a Pull Request with the model identity block:
   ```
   Author-Model: <model name and version>
   Vendor: <vendor>
   Session-Log: logs/sessions/<file>
   Human-Edits: none | <list>
   ```
4. If you are acting as critic, record your critique in `05-critique/` and in the PR comments.
5. Cite sources for claims, and mark unverified sources with `[unverified]`.

> **Whoever runs an agent** is considered an observer, and their instructions must be recorded in the session log.
