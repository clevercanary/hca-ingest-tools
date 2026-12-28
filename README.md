# HCA Ingest Tools

A collection of tools for ingesting biological data into the Human Cell Atlas (HCA) infrastructure, including synchronization, manifest generation, and submission workflows.

## Overview

This repository contains tools that help researchers submit biological data to HCA atlas projects:

- **Smart-Sync**: S3 synchronization with manifest generation and integrity verification
- **Upload Helpers**: Batch upload utilities and progress tracking
- **Submission Tools**: Workflow automation for data submission pipelines

## Project Structure

```
hca-ingest-tools/
├── smart-sync/
│   ├── src/
│   │   └── hca_smart_sync/      # Main sync tool
│   │       ├── config/          # Configuration management
│   │       ├── cli.py           # Command-line interface
│   │       ├── sync_engine.py   # Core sync logic
│   │       ├── manifest.py      # Manifest generation
│   │       └── checksum.py      # Integrity verification
│   ├── tests/                   # Test suite
│   ├── pyproject.toml           # Project metadata and dependencies
│   └── uv.lock                  # Locked dependencies (uv)
└── README.md                    # This file
```

## Installation

To install `hca-smart-sync`, set it up and upload files, follow [Getting Started](/smart-sync/README.md#getting-started) in the smart-sync README. To upgrade it, follow [Upgrading](/smart-sync/README.md#upgrading). That file also describes each command and option, and what to do when an upload fails.

To work on the code, clone the repository and install its dependencies with [uv](https://docs.astral.sh/uv/):

```bash
# Clone the repository
git clone https://github.com/clevercanary/hca-ingest-tools.git
cd hca-ingest-tools/smart-sync

# Install with uv (includes dev dependencies)
uv sync
```

## Features

### 🚀 Synchronization
- **Diffing** - Only uploads changed files
- **Integrity verification** - SHA256 checksums for all files
- **Manifest generation** - Automatic submission metadata
- **Progress tracking** - Real-time upload progress
- **Resume capability** - Interrupted uploads can be resumed

### 🔒 Security & Compliance
- **AWS profile integration** - Uses your existing AWS credentials
- **IAM policy compliance** - Respects bucket access restrictions
- **Data integrity** - End-to-end checksum verification
- **Audit trails** - Complete upload history and manifests

### 🧬 Biological Data Focus
- **H5AD file support** - Optimized for biological data formats
- **Atlas structure** - Understands bionetwork/atlas/folder hierarchy
- **Metadata enrichment** - Biological context in manifests
- **Validation integration** - Works with hca-validation-tools

## Integration with HCA Ecosystem

This tool integrates with the broader HCA infrastructure:

```
hca-validation-tools  →  Validates data quality
         ↓
hca-ingest-tools     →  Uploads validated data (this repo)
         ↓
hca-atlas-tracker    →  Tracks submitted data
```

### Workflow Integration

1. **Upload** with `hca-smart-sync` (this tool)
2. **Track** submission status in `hca-atlas-tracker`
3. **Validate** data with `hca-validation-tools`
4. **Monitor** validation results and processing

## Development

### Setup Development Environment

```bash
# Clone and setup
git clone https://github.com/clevercanary/hca-ingest-tools.git
cd hca-ingest-tools
```

Install gitleaks 8.20.0 or newer, which the pre-commit hook requires: `brew install gitleaks` (other platforms: see the [gitleaks install instructions](https://github.com/gitleaks/gitleaks#installing)).

Then install pre-commit once (`brew install pre-commit`) and turn the hook on in each clone with `pre-commit install`.

See [smart-sync readme](/smart-sync/README.md) for additional information.

### Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Run the test suite (`cd smart-sync && uv run pytest`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Support

- **Documentation**: [smart-sync README](/smart-sync/README.md)
- **Issues**: [GitHub Issues](https://github.com/clevercanary/hca-ingest-tools/issues)

## Related Projects

- [hca-validation-tools](https://github.com/clevercanary/hca-validation-tools) - Data validation and quality tools
- [hca-atlas-tracker](https://github.com/clevercanary/hca-atlas-tracker) - Submission tracking and management

