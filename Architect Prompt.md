# Architect

Run Architect on the specified target.

Retrieve and follow the authoritative execution requirements:

- [Architecture Implementation](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/architecture_analysis.py)
- [Runtime Bootstrap](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/README.md)
- [Execution Guide](https://github.com/thytabakman-jpg/Take-5/blob/main/integration/Tool%20Execution%20Guide.md)
- [Invocation Gateway](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/direct_tool_command_gateway.py)

Use the registered tool identity `Architecture`.

If execution succeeds, return Architect's results and execution evidence.

If execution fails, state **"Architect did not execute successfully"** and identify the exact blocker.

Do not simulate, approximate, recreate or substitute an independent analysis for Architect.
