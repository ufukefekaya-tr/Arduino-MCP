"""Etkin ESP-IDF ortamında stdio ve geçici proje testi. Cihaza erişmez."""
import argparse
import asyncio
import os
import sys
import tempfile
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def kontrol(derle):
    idf = Path(os.environ["IDF_PATH"]) / "tools" / "idf.py"
    with tempfile.TemporaryDirectory(prefix="idf_mcp_") as dizin:
        kok = Path(dizin).resolve()
        proje = kok / "ilk_deneme"
        ortam = dict(os.environ, IDF_TARGET="esp32")
        ortam.pop("IDF_MCP_WORKSPACE_FOLDER", None)
        sunucu = StdioServerParameters(
            command=sys.executable,
            args=[str(idf), "mcp-server"],
            cwd=str(kok),
            env=ortam,
        )
        async with stdio_client(sunucu) as (oku, yaz):
            async with ClientSession(oku, yaz) as oturum:
                await oturum.initialize()
                araclar = sorted(t.name for t in (await oturum.list_tools()).tools)
                kaynaklar = sorted(str(r.uri) for r in (await oturum.list_resources()).resources)
                print(f"{len(araclar)} araç", *araclar, flush=True)
                print(f"{len(kaynaklar)} kaynak", *kaynaklar, flush=True)

                sonuc = await oturum.call_tool("create_project", {"name": proje.name, "path": str(kok)})
                if sonuc.isError or not (proje / "CMakeLists.txt").is_file() or not (proje / "main").is_dir():
                    raise RuntimeError(str(sonuc.content))
                print("create_project OK", flush=True)
                if derle:
                    sonuc = await oturum.call_tool("build_project", {"project_dir": str(proje)})
                    dosya = proje / "build" / "ilk_deneme.bin"
                    if sonuc.isError or not dosya.is_file() or not dosya.stat().st_size:
                        raise RuntimeError(str(sonuc.content))
                    print("build_project OK", dosya.name, dosya.stat().st_size, "bayt")


if __name__ == "__main__":
    secenek = argparse.ArgumentParser(description=__doc__)
    secenek.add_argument("--build", action="store_true", help="Geçici projeyi ESP32 için derle")
    if "IDF_PATH" not in os.environ:
        sys.exit("Önce ESP-IDF ortamını etkinleştirin.")
    asyncio.run(kontrol(secenek.parse_args().build))
