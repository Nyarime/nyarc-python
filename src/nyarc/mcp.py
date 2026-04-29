"""MCP Client for Nyarc MCP Server."""
import json, urllib.request

class MCPClient:
    def __init__(self, host="127.0.0.1", port=8888):
        self.base_url = f"http://{host}:{port}"
    
    def call(self, method, params=None):
        payload = {"jsonrpc": "2.0", "method": method, "id": 1}
        if params: payload["params"] = params
        data = json.dumps(payload).encode()
        req = urllib.request.Request(f"{self.base_url}/mcp", data=data,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    
    def tools(self):
        return self.call("tools/list")
    
    def detect(self, path):
        return self.call("tools/call", {"name": "detect", "arguments": {"path": path}})
    
    def unpack(self, path, output=None):
        args = {"path": path}
        if output: args["output"] = output
        return self.call("tools/call", {"name": "unpack", "arguments": args})
