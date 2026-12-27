"""Bu kuruluma ait MCP istemci ayarını yazdırır. Dosya değiştirmez."""
import json
import shutil
import sys
from pathlib import Path

sunucu = Path(__file__).resolve().parents[1] / "arduino_mcp.py"
cli = shutil.which("arduino-cli")
if not cli:
    sys.exit("arduino-cli bulunamadı. Kurulumu ve PATH ayarını kontrol edin.")
if not sunucu.is_file():
    sys.exit("arduino_mcp.py bulunamadı. Betiği depo içinden çalıştırın.")

ayar = {
    "command": sys.executable,
    "args": [str(sunucu)],
    "env": {
        "ARDUINO_CLI": cli,
        "ARDUINO_FQBN": "arduino:avr:uno",
        "ARDUINO_MCP_AUTO_LIBS": "0",
        "ARDUINO_MCP_LIVE_WINDOW": "0",
        "ARDUINO_MCP_BROWSER": "0",
        "ARDUINO_MCP_IDE_VERIFY": "0",
    },
}
if sys.argv[1:] == ["--codex"]:
    print("[mcp_servers.arduino-uno]")
    for anahtar in ("command", "args"):
        print(anahtar, "=", json.dumps(ayar[anahtar], ensure_ascii=False))
    print('enabled_tools = ["check_sketch", "pin_check", "size"]')
    print("tool_timeout_sec = 180")
    print("[mcp_servers.arduino-uno.env]")
    for anahtar, deger in ayar["env"].items():
        print(anahtar, "=", json.dumps(deger, ensure_ascii=False))
elif len(sys.argv) == 1:
    print(json.dumps({"mcpServers": {"arduino-uno": ayar}}, indent=2))
else:
    sys.exit("Kullanım: python rehber/ayar.py [--codex]")
