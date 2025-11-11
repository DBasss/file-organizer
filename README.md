# File Organizer 

A powerful Python command-line tool to automatically organize, clean, and manage files in any directory. Perfect for decluttering Downloads folders, organizing project files, and maintaining a clean file system.

---

## Features

- **Automatic Organization**: Sorts files into categorized folders (Images, Documents, Videos, Audio, Code, etc.)
- **Duplicate Detection**: Finds duplicate files using MD5 hash comparison
- **Smart Cleanup**: Removes duplicate files while keeping one copy
- **Directory Statistics**: Provides detailed breakdown of file types and sizes
- **Safe Mode**: Dry-run option to preview changes before execution
- **Detailed Logging**: Creates timestamped logs of all operations
- **Smart Conflict Resolution**: Automatically handles duplicate filenames

---

## Quick Start

### Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses standard library only)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/DBasss/file-organizer.git
cd file-organizer
```

2. Make the script executable (optional):
```bash
chmod +x file_organizer.py
```

3. Run it:
```bash
python file_organizer.py --help
```

---

## Usage

### Organize Files by Type

Preview what will happen (dry run):
```bash
python file_organizer.py organize ~/Downloads --dry-run
```

Actually organize files:
```bash
python file_organizer.py organize ~/Downloads
```

### Find Duplicate Files

```bash
python file_organizer.py duplicates ~/Documents
```

### Remove Duplicate Files

Preview duplicates to be removed:
```bash
python file_organizer.py remove-duplicates ~/Downloads --dry-run
```

Actually remove duplicates:
```bash
python file_organizer.py remove-duplicates ~/Downloads
```

### Get Directory Statistics

```bash
python file_organizer.py stats ~/Downloads
```

---

## Supported File Types

| Category | Extensions |
|----------|-----------|
| **Images** | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp |
| **Documents** | .pdf, .doc, .docx, .txt, .odt, .xls, .xlsx, .ppt, .pptx |
| **Videos** | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| **Audio** | .mp3, .wav, .flac, .aac, .ogg, .m4a |
| **Archives** | .zip, .rar, .7z, .tar, .gz, .bz2 |
| **Code** | .py, .java, .js, .html, .css, .cpp, .c, .h, .json, .xml |
| **Executables** | .exe, .msi, .app, .deb, .rpm |
| **Others** | Any other file types |

---

## Screenshots

### Before Organization
<img width="975" height="979" alt="Before Organization" src="https://github.com/user-attachments/assets/27121644-a83d-418e-82c3-4c478da8bbef" />

### After Organization
<img width="975" height="749" alt="After Organization - Folders" src="https://github.com/user-attachments/assets/0c055782-771b-4bc9-809d-282b09f34ac7" />

<img width="916" height="1108" alt="After Organization - Files Sorted" src="https://github.com/user-attachments/assets/1d1f8c93-5fad-4aab-95a9-d0f7a30fd1d0" />

### Example Output
<img width="975" height="594" alt="Example Terminal Output" src="https://github.com/user-attachments/assets/cd2ddb23-eed6-4d33-bb36-a45d87d39771" />

---

## Safety Features

- **Dry Run Mode**: Preview all changes before execution with `--dry-run`
- **Detailed Logging**: Every operation is logged with timestamps
- **Duplicate Name Handling**: Automatically renames files to avoid overwriting
- **Error Handling**: Gracefully handles permission errors and missing files

---

## Advanced Usage

### Organize Current Directory
```bash
python file_organizer.py organize .
```

### Custom Directory with Spaces
```bash
python file_organizer.py organize "C:\Users\YourName\My Documents"
```

### Chain Commands
```bash
# First check stats
python file_organizer.py stats ~/Downloads

# Find duplicates
python file_organizer.py duplicates ~/Downloads

# Remove duplicates (dry run first!)
python file_organizer.py remove-duplicates ~/Downloads --dry-run

# Then organize
python file_organizer.py organize ~/Downloads --dry-run
```

---

## Use Cases

- **Clean up Downloads folder**: Automatically sort hundreds of mixed files
- **Organize project directories**: Keep code, docs, and media separate
- **Find space wasters**: Identify and remove duplicate files
- **Maintain file systems**: Regular cleanup and organization
- **Backup preparation**: Organize files before backing up

---

## Future Enhancements

- [ ] Custom file category definitions
- [ ] Organize by date (year/month folders)
- [ ] GUI version
- [ ] Undo functionality
- [ ] File size filters
- [ ] Regex-based custom rules
- [ ] Cloud storage integration

---

## Technologies Used

- **Backend**: Python 3
- **IDE**: Visual Studio Code
- **Libraries**: Standard Library (os, shutil, hashlib, pathlib, argparse)
- **Key Modules**: 
  - File system operations
  - MD5 hashing for duplicate detection
  - Command-line argument parsing

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Kevin Do**
- GitHub: [@DBasss](https://github.com/DBasss)
- LinkedIn: [Kevin Do](https://www.linkedin.com/in/kevin-do-570132327)

---

**Thanks For Checking It Out ◎[▪‿▪]◎**

**Note**: Always use `--dry-run` first to preview changes before actually modifying your files!
