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
