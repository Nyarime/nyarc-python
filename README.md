# Nyarc Python SDK

Python wrapper for [Nyarc](https://nyarc.bbie.net) firmware security audit tool.

## Install

```
pip install nyarc
```

## Quick Start

```python
import nyarc

# Detect firmware format
print(nyarc.detect("firmware.bin"))

# Unpack firmware
result = nyarc.unpack("firmware.bin", output_dir="./out")

# iKuai specific
nyarc.ikuai.unpack("iKuai.iso", "./ikuai-out")
nyarc.ikuai.audit("./ikuai-out/rootfs")

# MCP client
client = nyarc.MCPClient(port=8888)
print(client.tools())
```

## Requirements

- Python ≥ 3.8
- Nyarc CLI binary installed
