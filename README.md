# envpipe

**Securely inject secrets from cloud parameter stores or encrypted files into any child process stdin/env without writing decrypted values to disk.**

Managing local `.env` files or CI secret injection often leads to accidental leakage into logs, shared disk storage, or unencrypted backups. `envpipe` bridges secrets directly into memory for short-lived child processes.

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

- Does not manage persistent secret storage or rotation.
- Only supports local child process spawning.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
