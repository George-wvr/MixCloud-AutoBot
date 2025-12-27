# MixCloud Auto Uploader

> **Note:** Project is in early development — functionality and features are still being built.

MixCloud Auto Uploader is a Python-based tool designed to automate the upload of audio shows and tracks to Mixcloud. It is primarily aimed at radio stations, but DJs and other content creators may also find it useful. The application allows multiple audio files in a folder to be uploaded along with metadata (title and artwork) defined in configuration files.

Currently, the tool is focused on **local automation**, with minimal dependencies and no external servers required.

---

## Features (Current)

- Upload multiple audio files from a folder to Mixcloud
- Match each audio file with a configuration record (currently a `.txt` file) to assign:
  - Show or track name
  - Associated image/artwork
- Basic handling of multiple files in a folder

---

## Planned Features

- Graphical User Interface (Tkinter-based) for easier setup and monitoring
- Guided authentication flow for Mixcloud accounts
- Replace `.txt` configuration files with a **SQLite database** for better persistence and reliability
- Upload queue to enforce correct sequential order of shows
- Optional upload delays to control timing between shows
- Enhanced logging and error handling
- Extensibility for additional platforms or accounts in the future

---

## Installation

This project is in early development. Currently, the only dependency is:

```bash
pip install requests
```
Additional dependencies will be added as new features are implemented.

---

## Usage

1. Place audio files in the folder "Shows".
2. Create configuration records (.txt files) specifying:
  - Show/track name
  - Associated artwork
3. Run the script to upload files to Mixcloud according to the configuration.

(A GUI and guided workflow will be added in future versions.)

---

## Contributing

Contributions are welcome! Since this project is in early development, the main ways to contribute right now include:
- Testing and reporting issues
- Improving file configuration handling
- Suggestions for queue and scheduling logic

Please follow standard GitHub pull request practices.
