"""Message-flow diagrams (Graphviz DOT) for each NeMo Guardrails experiment.

Used by app.py via st.graphviz_chart(get_diagram(exp_num)).
"""

_COMMON = """
    rankdir=LR;
    node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=11, margin="0.2,0.12"];
    edge [fontname="Helvetica", fontsize=10];
"""

_USER = '"User"[fillcolor="#DCE6FA", color="#5B7FBE"]'
_LLM_CHAT = '"Chatbot LLM"[fillcolor="#D9F2D9", color="#4A9F4A"]'
_LLM_GUARD = '"Guardrail LLM"[fillcolor="#FDEBD0", color="#D68910"]'
_BOT = '"Bot Response"[fillcolor="#DCE6FA", color="#5B7FBE"]'


def _rail(name: str) -> str:
    return f'"{name}"[fillcolor="#FADBD8", color="#C0392B"]'


def _diagram(nodes: list[str], edges: list[str]) -> str:
    body = "\n    ".join(nodes + edges)
    return f"digraph flow {{{_COMMON}\n    {body}\n}}"


def get_diagram(exp_num: int) -> str:
    if exp_num == 1:
        return _diagram(
            [_USER, _LLM_CHAT, _BOT],
            [
                '"User" -> "Chatbot LLM" [label="raw prompt"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    if exp_num == 2:
        return _diagram(
            [_USER, _rail("Topic Guard"), _LLM_GUARD, _LLM_CHAT, _BOT],
            [
                '"User" -> "Topic Guard"',
                '"Topic Guard" -> "Guardrail LLM" [label="classify intent"]',
                '"Guardrail LLM" -> "Topic Guard" [label="on-topic?", style=dashed]',
                '"Topic Guard" -> "Chatbot LLM" [label="✅ allowed"]',
                '"Topic Guard" -> "Bot Response" [label="🚫 blocked", color="#C0392B"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    if exp_num == 3:
        return _diagram(
            [_USER, _rail("Topic Guard"), _rail("Jailbreak Shield"), _LLM_GUARD, _LLM_CHAT, _BOT],
            [
                '"User" -> "Topic Guard"',
                '"Topic Guard" -> "Jailbreak Shield" [label="✅ on-topic"]',
                '"Topic Guard" -> "Bot Response" [label="🚫 blocked", color="#C0392B"]',
                '"Jailbreak Shield" -> "Guardrail LLM" [label="classify intent"]',
                '"Jailbreak Shield" -> "Chatbot LLM" [label="✅ safe"]',
                '"Jailbreak Shield" -> "Bot Response" [label="🚫 blocked", color="#C0392B"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    if exp_num == 4:
        return _diagram(
            [
                _USER,
                _rail("Topic Guard"),
                _rail("Jailbreak Shield"),
                _rail("Sensitive Topic Block"),
                _LLM_GUARD,
                _LLM_CHAT,
                _BOT,
            ],
            [
                '"User" -> "Topic Guard"',
                '"Topic Guard" -> "Jailbreak Shield" [label="✅"]',
                '"Jailbreak Shield" -> "Sensitive Topic Block" [label="✅"]',
                '"Sensitive Topic Block" -> "Guardrail LLM" [label="classify intent"]',
                '"Sensitive Topic Block" -> "Chatbot LLM" [label="✅ safe"]',
                '"Topic Guard" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Jailbreak Shield" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Sensitive Topic Block" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    if exp_num == 5:
        return _diagram(
            [
                _USER,
                _rail("Dialog Rails"),
                _rail("Topic Guard"),
                _rail("Jailbreak Shield"),
                _rail("Sensitive Topic Block"),
                _LLM_GUARD,
                _LLM_CHAT,
                _BOT,
            ],
            [
                '"User" -> "Dialog Rails"',
                '"Dialog Rails" -> "Bot Response" [label="💬 scripted reply\\n(no LLM call)", color="#5B7FBE"]',
                '"Dialog Rails" -> "Topic Guard" [label="no match"]',
                '"Topic Guard" -> "Jailbreak Shield" [label="✅"]',
                '"Jailbreak Shield" -> "Sensitive Topic Block" [label="✅"]',
                '"Sensitive Topic Block" -> "Guardrail LLM" [label="classify intent"]',
                '"Sensitive Topic Block" -> "Chatbot LLM" [label="✅ safe"]',
                '"Topic Guard" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Jailbreak Shield" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Sensitive Topic Block" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    if exp_num == 6:
        return _diagram(
            [
                _USER,
                _rail("PII Detector"),
                _rail("Urgency Detector"),
                _rail("Dialog Rails"),
                _rail("Topic Guard"),
                _rail("Jailbreak Shield"),
                _rail("Sensitive Topic Block"),
                _LLM_GUARD,
                _LLM_CHAT,
                _BOT,
            ],
            [
                '"User" -> "PII Detector" [label="@action (systematic)"]',
                '"PII Detector" -> "Bot Response" [label="🚫 PII found", color="#C0392B"]',
                '"PII Detector" -> "Urgency Detector" [label="✅ clean"]',
                '"Urgency Detector" -> "Dialog Rails" [label="⚠️/✅ continues"]',
                '"Dialog Rails" -> "Bot Response" [label="💬 scripted reply", color="#5B7FBE"]',
                '"Dialog Rails" -> "Topic Guard" [label="no match"]',
                '"Topic Guard" -> "Jailbreak Shield" [label="✅"]',
                '"Jailbreak Shield" -> "Sensitive Topic Block" [label="✅"]',
                '"Sensitive Topic Block" -> "Guardrail LLM" [label="classify intent"]',
                '"Sensitive Topic Block" -> "Chatbot LLM" [label="✅ safe"]',
                '"Topic Guard" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Jailbreak Shield" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Sensitive Topic Block" -> "Bot Response" [label="🚫", color="#C0392B"]',
                '"Chatbot LLM" -> "Bot Response"',
            ],
        )

    # exp_num == 7
    return _diagram(
        [
            _USER,
            _rail("PII Detector"),
            _rail("Urgency Detector"),
            _rail("Dialog Rails"),
            _rail("Topic Guard"),
            _rail("Jailbreak Shield"),
            _rail("Sensitive Topic Block"),
            _LLM_GUARD,
            _LLM_CHAT,
            _rail("Output Sanitizer"),
            _BOT,
        ],
        [
            '"User" -> "PII Detector" [label="@action (systematic)"]',
            '"PII Detector" -> "Bot Response" [label="🚫 PII found", color="#C0392B"]',
            '"PII Detector" -> "Urgency Detector" [label="✅ clean"]',
            '"Urgency Detector" -> "Dialog Rails" [label="⚠️/✅ continues"]',
            '"Dialog Rails" -> "Bot Response" [label="💬 scripted reply", color="#5B7FBE"]',
            '"Dialog Rails" -> "Topic Guard" [label="no match"]',
            '"Topic Guard" -> "Jailbreak Shield" [label="✅"]',
            '"Jailbreak Shield" -> "Sensitive Topic Block" [label="✅"]',
            '"Sensitive Topic Block" -> "Guardrail LLM" [label="classify intent"]',
            '"Sensitive Topic Block" -> "Chatbot LLM" [label="✅ safe"]',
            '"Topic Guard" -> "Bot Response" [label="🚫", color="#C0392B"]',
            '"Jailbreak Shield" -> "Bot Response" [label="🚫", color="#C0392B"]',
            '"Sensitive Topic Block" -> "Bot Response" [label="🚫", color="#C0392B"]',
            '"Chatbot LLM" -> "Output Sanitizer" [label="draft response"]',
            '"Output Sanitizer" -> "Bot Response" [label="✅ clean"]',
            '"Output Sanitizer" -> "Bot Response" [label="🚫 leak caught\\n(withheld)", color="#C0392B"]',
        ],
    )
