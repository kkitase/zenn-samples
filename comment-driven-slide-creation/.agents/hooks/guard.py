#!/usr/bin/env python3
"""スライド編集以外の危険操作（削除・共有変更・機密参照）を防ぐ PreToolUse フック。"""

import json
import re
import sys

# ブロック対象のコマンドと機密パス（必要に応じて調整）
DENY_CMD = re.compile(
    r"\b(rm\s+-rf|trash|delete-doc|empty-trash|share|remove-permission|curl|wget)\b",
    re.IGNORECASE,
)
DENY_PATH = re.compile(
    r"(\.env|secrets|token\.json|mcp_config\.json|\.ssh)",
    re.IGNORECASE,
)


def main() -> None:
    payload = json.load(sys.stdin)
    tool = payload.get("toolCall", {})
    name = tool.get("name", "")
    args = tool.get("args", {})

    if name == "run_command":
        cmd = str(args.get("CommandLine", ""))
        if DENY_CMD.search(cmd) or DENY_PATH.search(cmd):
            print(
                json.dumps(
                    {
                        "decision": "deny",
                        "reason": "スライド編集以外の危険操作または機密参照のためブロックしました。",
                    },
                    ensure_ascii=False,
                )
            )
            return
    elif name == "read_file":
        path = str(args.get("Path", ""))
        if DENY_PATH.search(path):
            print(
                json.dumps(
                    {
                        "decision": "deny",
                        "reason": "機密ファイルの読み取りは禁止されています。",
                    },
                    ensure_ascii=False,
                )
            )
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
