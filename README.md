# envpipe

**Inject secrets from cloud stores or encrypted files directly into child processes without ever writing them to disk, keeping your pipelines safe.**

Local `.env` files or CI secret injection often leak secrets into logs, shared disks, or unencrypted backups.
Writing decrypted values to disk can expose them to unauthorized access, making pipelines vulnerable.

## Example

```bash
$ python -c 'import envpipe; print(envpipe.__version__)'
0.1.0
```

## Install

```bash
pip install -e ".[dev]"
```

## Usage

- `envpipe --help`: display usage instructions and options.

## How it works

- Resolves secret references from environment or config.
- Fetches and decrypts secrets entirely in memory.
- Spawns child process with injected environment or stdin stream.
- Cleans up sensitive buffers immediately after process exit.

## Limitations

- Does **not** provide persistent secret storage, rotation, or lifecycle management; it only injects secrets at runtime.
- Only supports spawning local child processes; it cannot inject secrets into remote services or containers.
- No built‑in validation of secret integrity or authenticity – it trusts the source you configure.
- Not tested on Windows platforms; the current CI runs on Linux/macOS only.
- Requires Python 3.8+ and the presence of the target executable in the current environment.
- Secrets are kept in memory only; if the child process logs environment variables, they may still be exposed.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
