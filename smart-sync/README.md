# HCA Smart-Sync

S3 data synchronization for HCA Atlas source datasets and integrated objects.

## Features

- **Synchronization** - Uploads only new and changed files
- **SHA256 checksums** - Stores each file's checksum with the uploaded file
- **Manifest generation** - Automatic upload manifests
- **Progress tracking** - Real-time upload progress
- **Environment support** - Separate prod and dev buckets
- **Dry run mode** - Preview changes before uploading

## Getting Started

Follow these steps in order the first time you upload.

### 1. Install the AWS CLI

Follow the [AWS CLI install instructions](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html). On a Mac with Homebrew, run `brew install awscli`. Then check the installation:

```bash
aws --version
```

Optional: also install [s5cmd](https://github.com/peak/s5cmd). On a Mac with Homebrew, run `brew install s5cmd`. `hca-smart-sync` uploads with s5cmd when it is installed, and recommends s5cmd for faster uploads. The AWS CLI is required with or without s5cmd.

### 2. Get your AWS access keys

Ask the HCA Atlas Tracker admin for an AWS Access Key ID and an AWS Secret Access Key. The admin creates keys that allow uploads to your atlases only. Treat the keys like passwords. [Where files go, and what your credentials allow](#where-files-go-and-what-your-credentials-allow) describes what the keys allow.

### 3. Save the keys in an AWS profile

An AWS profile stores your keys on your computer under a name. Name the profile `hca-tracker-upload`. The examples in this document use that name.

```bash
aws configure --profile hca-tracker-upload
# Enter at the prompts:
#   AWS Access Key ID
#   AWS Secret Access Key
#   Default region name: us-east-1
#   Default output format: json
```

Check that the profile works:

```bash
aws sts get-caller-identity --profile hca-tracker-upload
```

The command prints your AWS user and account number. Do not paste that output into a public issue.

### 4. Install `hca-smart-sync`

`hca-smart-sync` needs Python 3.10 or newer. Install it with [pipx](https://pipx.pypa.io/stable/how-to/install-pipx.html) or [uv](https://docs.astral.sh/uv/getting-started/installation/). Use whichever tool you prefer.

```bash
# With pipx
pipx ensurepath
pipx install hca-smart-sync

# With uv
uv tool update-shell
uv tool install hca-smart-sync
```

`pipx ensurepath` and `uv tool update-shell` add the folder that holds the `hca-smart-sync` command to your shell's path. Run the command for your tool once, then restart the shell.

To run the newest release without installing it, use `uvx`, which comes with uv. In any command, write `uvx hca-smart-sync@latest` where you would write `hca-smart-sync`:

```bash
uvx hca-smart-sync@latest sync gut-v1 source-datasets
```

### 5. Check the installation

```bash
hca-smart-sync --version
```

The command prints `hca-smart-sync` and the installed version number.

### 6. Save your default profile and atlas

```bash
hca-smart-sync config init
```

Enter `hca-tracker-upload` as the AWS profile, and your atlas, such as `gut-v1`, as the default atlas. Then check the saved settings:

```bash
hca-smart-sync config show
```

### 7. Prepare your upload folders

Put the `.h5ad` files of your source datasets in one folder, and the `.h5ad` files of your integrated objects in another. `hca-smart-sync` uploads only the files directly in a folder, so use no subfolders.

```
gut-v1/
├── source-datasets/
│   ├── johnson2020.h5ad
│   └── smith2022.h5ad
└── integrated-objects/
    └── all-gut-cells.h5ad
```

### 8. Upload

```bash
# Source datasets
cd gut-v1/source-datasets
hca-smart-sync sync source-datasets --dry-run   # preview the upload
hca-smart-sync sync source-datasets

# Integrated objects
cd ../integrated-objects
hca-smart-sync sync integrated-objects
```

`hca-smart-sync sync` shows the files it will upload and asks you to confirm.

To upload a corrected file, keep its file name:

1. Copy the corrected file into the upload folder, over the earlier file of the same name.
2. Run the same command again.

`hca-smart-sync` treats a file with the same name as the same file. It uploads only the files whose content changed, and the bucket keeps each upload as a new version of that file. If you rename a file, `hca-smart-sync` uploads it as a new file, and the file with the old name stays in the bucket.

## Upgrading

Upgrade to the newest release before you upload to an atlas for the first time, and when `hca-smart-sync` reports `Unknown atlas` for an atlas that the HCA Atlas Tracker lists. Each release contains the list of atlases known when that release was made.

Check which version you have:

```bash
hca-smart-sync --version
```

Upgrade with the same tool you used to install:

```bash
# With pipx
pipx upgrade hca-smart-sync

# With uv
uv tool upgrade hca-smart-sync
```

`uvx hca-smart-sync@latest` runs the newest release each time, so you do not need to upgrade.

## Commands

### `hca-smart-sync sync`

Upload the `.h5ad` files in a folder to an atlas. The command does not upload files in subfolders.

```bash
hca-smart-sync sync [ATLAS] FILE_TYPE [OPTIONS]
```

- `ATLAS` - The atlas name with its version, such as `gut-v1` or `immune-v1`. Leave it out to use the atlas in your [settings file](#settings-file).
- `FILE_TYPE` - `source-datasets` or `integrated-objects`. Always required. When you name an atlas, the file type comes second.

| Option | What it does |
| --- | --- |
| `--profile NAME` | Use this AWS profile. The default is the profile in your settings file. When the settings file has no profile, the `AWS_PROFILE` environment variable or your default AWS profile applies. |
| `--local-path PATH` | Scan this folder. The default is the current folder. |
| `--dry-run` | Show the upload plan and upload nothing. |
| `--force` | Upload every `.h5ad` file in the folder, including files that match the copy in the bucket. |
| `--environment [prod\|dev]` | Upload to the production bucket (the default) or to the dev bucket. |
| `--verbose` | When a sync fails, also print the Python error trace. |

```bash
# Sync integrated objects for immune atlas
hca-smart-sync sync immune-v1 integrated-objects --profile hca-tracker-upload

# File type only (uses the atlas and profile in the settings file)
hca-smart-sync sync source-datasets

# Upload from a specific folder
hca-smart-sync sync immune-v1 source-datasets --local-path /data/immune/batch1

# Upload to the dev bucket
hca-smart-sync sync gut-v1 source-datasets --environment dev
```

### `hca-smart-sync config init`

Save a default AWS profile and a default atlas in the settings file. The command asks for each one and shows the current value. Press Enter to keep the current value.

```
AWS Profile [current: hca-tracker-upload]:
Default Atlas [current: gut-v1]: immune-v1
```

### `hca-smart-sync config show`

Show the settings file's path and the saved profile and atlas.

### Settings file

`hca-smart-sync config init` writes the settings file at `~/.hca-smart-sync/config.yaml`:

```yaml
profile: hca-tracker-upload
atlas: gut-v1
```

`hca-smart-sync sync` uses a value from the settings file only when the command line does not give that value. With the file above, `hca-smart-sync sync immune-v1 source-datasets --profile other-profile` uploads to `immune-v1` with `other-profile`, and `hca-smart-sync sync source-datasets` uploads to `gut-v1` with `hca-tracker-upload`.

### Getting Help

```bash
# Show all available commands
hca-smart-sync --help

# Show sync command options
hca-smart-sync sync --help

# Show version
hca-smart-sync --version
```

## How an upload works

`hca-smart-sync sync` works in eight steps, and prints a line for each one:

1. **Checks that the AWS CLI is installed.**
2. **Checks your credentials.** The command stops when they cannot list the atlas's folder for the file type, or cannot read the bucket's region.
3. **Chooses the upload tool:** s5cmd when it is installed, else the AWS CLI.
4. **Scans the folder for `.h5ad` files** and calculates the SHA256 checksum of each one. The scan does not look in subfolders. The command prints nothing while it calculates a checksum, which takes time for a large file.
5. **Compares each file with the bucket** and shows the upload plan: each file's name, size, checksum and the reason for the upload.
   - `new`: the bucket has no file of that name.
   - `changed`: the bucket has the file with a different checksum or size, or with no stored checksum.
   - `forced`: you passed `--force`.

   The plan leaves out a file that the bucket holds with the same checksum and size. A dry run ends after the plan. Otherwise the command asks `Proceed with upload?`.
6. **Writes a manifest into the scanned folder,** as `manifest-<date>-<time>.json`. A manifest is a JSON file that lists each planned file with its size and checksum.
7. **Uploads each file,** and stores the file's checksum with it in the bucket as `source-sha256` metadata.
8. **Uploads the manifest** to the atlas's `manifests/` folder, when at least one file was uploaded. The local copy of the manifest stays in your folder.

## Where files go, and what your credentials allow

`hca-smart-sync` uploads to the production bucket, `hca-atlas-tracker-data`, unless you pass `--environment dev`, which selects `hca-atlas-tracker-data-dev`. In each bucket, an atlas has three folders under the folder of its HCA Biological Network:

```
hca-atlas-tracker-data/
└── <network>/
    └── <atlas>/
        ├── source-datasets/      # .h5ad files
        ├── integrated-objects/   # .h5ad files
        └── manifests/            # upload manifests (.json)
```

For example, `hca-smart-sync sync gut-v1 source-datasets` uploads to `s3://hca-atlas-tracker-data/gut/gut-v1/source-datasets/`.

The HCA Atlas Tracker admin creates your AWS access keys for the atlases you upload to. With the keys you can:

- list the three folders of each of those atlases
- upload and read `.h5ad` files directly in `source-datasets/` and `integrated-objects/`
- upload and read `.json` manifests in `manifests/`

Your keys do not allow an upload to another atlas, an upload of another file type, or an upload into a subfolder. To upload to another atlas, ask the HCA Atlas Tracker admin to add that atlas to your keys.

## Troubleshooting

### `Unknown atlas: <name>`

Your release of `hca-smart-sync` does not list that atlas. Check the spelling of the atlas name and its version number, as in `gut-v1`, then follow [Upgrading](#upgrading).

`hca-smart-sync config init` prints the same message for a default atlas it does not list, and saves neither the profile nor the atlas.

### `Error: Atlas is required.`

The command named no atlas, and the settings file has none. Name the atlas, or save a default:

```bash
hca-smart-sync sync gut-v1 source-datasets
# or
hca-smart-sync config init
```

### `Error: File type required`

Name the file type in the command: `source-datasets` or `integrated-objects`. The same applies to `Error: Unrecognized file type`. When the command names an atlas, the atlas comes first and the file type second.

### `AWS CLI is required but not found on your system.`

Follow step 1 of [Getting Started](#getting-started).

### `Sync failed: The config profile (<name>) could not be found`

No AWS profile of that name is on this computer. Check the name you gave with `--profile` or saved in the settings file, or create the profile with `aws configure --profile <name>`.

### `S3 access validation failed. Cannot proceed with sync.`

`hca-smart-sync` could not list the atlas's folder for the file type, or could not read the bucket's region. Check these in order:

1. **The profile.** `hca-smart-sync config show` shows the saved profile. Pass another with `--profile`.
2. **The keys.** Run the check in step 3 of [Getting Started](#getting-started).
3. **The atlas.** Your keys work only for the atlases that the HCA Atlas Tracker admin created them for.
4. **The connection.** The same message appears when your computer cannot reach AWS.

### `No .h5ad files found in directory`

- Check that you are in the folder that holds the files, or name the folder with `--local-path`.
- Check that each file name ends in `.h5ad`.
- Move files out of subfolders. `hca-smart-sync` scans only the folder itself.

### An upload stopped partway

Run the command again without `--force`. `hca-smart-sync` skips each file that is already in the bucket with the same checksum and size, and uploads the rest. With `--force`, the command uploads every file again.

### A file failed to upload, and the command reported success

When one file fails, `hca-smart-sync` prints an error for that file and goes on to the next file. The run still ends with `Sync completed successfully`. Compare the number in `Uploaded N file(s)` with the number of files in the upload plan. When the numbers differ, run the command again without `--force` to upload the files that failed.

### `Sync failed: Failed to upload manifest`

Your files are uploaded. The HCA Atlas Tracker does not use the manifest, so you do not need to run the command again.
