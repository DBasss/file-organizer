import os
import shutil
import hashlib
from pathlib import Path
from collections import defaultdict
import argparse
from datetime import datetime

class FileOrganizer:
    """A tool to organize, clean, and manage files in directories."""
    
    # Default file type categories
    FILE_CATEGORIES = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
        'Code': ['.py', '.java', '.js', '.html', '.css', '.cpp', '.c', '.h', '.json', '.xml'],
        'Executables': ['.exe', '.msi', '.app', '.deb', '.rpm'],
    }
    
    def __init__(self, target_dir, dry_run=False):
        """Initialize the organizer with a target directory."""
        self.target_dir = Path(target_dir)
        self.dry_run = dry_run
        self.log_file = self.target_dir / f'organizer_log_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
        
    def log(self, message):
        """Log messages to console and file."""
        print(message)
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")
    
    def get_file_category(self, file_path):
        """Determine the category of a file based on its extension."""
        ext = file_path.suffix.lower()
        for category, extensions in self.FILE_CATEGORIES.items():
            if ext in extensions:
                return category
        return 'Others'
    
    def organize_by_type(self):
        """Organize files into folders based on their type."""
        self.log(f"{'[DRY RUN] ' if self.dry_run else ''}Starting organization of: {self.target_dir}")
        
        if not self.target_dir.exists():
            self.log(f"Error: Directory {self.target_dir} does not exist!")
            return
        
        files_moved = 0
        
        for item in self.target_dir.iterdir():
            # Skip directories and the log file itself
            if item.is_dir() or item == self.log_file:
                continue
            
            # Get category and create folder if needed
            category = self.get_file_category(item)
            category_folder = self.target_dir / category
            
            # Create category folder
            if not self.dry_run and not category_folder.exists():
                category_folder.mkdir()
                self.log(f"Created folder: {category}")
            
            # Move file
            destination = category_folder / item.name
            
            # Handle duplicate names
            counter = 1
            original_dest = destination
            while destination.exists():
                stem = original_dest.stem
                suffix = original_dest.suffix
                destination = category_folder / f"{stem}_{counter}{suffix}"
                counter += 1
            
            try:
                if not self.dry_run:
                    shutil.move(str(item), str(destination))
                self.log(f"{'Would move' if self.dry_run else 'Moved'}: {item.name} -> {category}/{destination.name}")
                files_moved += 1
            except Exception as e:
                self.log(f"Error moving {item.name}: {e}")
        
        self.log(f"{'Would move' if self.dry_run else 'Moved'} {files_moved} files")
    
    def find_duplicates(self):
        """Find duplicate files based on content (using MD5 hash)."""
        self.log(f"Searching for duplicates in: {self.target_dir}")
        
        hash_map = defaultdict(list)
        
        # Calculate hash for each file
        for item in self.target_dir.rglob('*'):
            if item.is_file() and item != self.log_file:
                try:
                    file_hash = self._get_file_hash(item)
                    hash_map[file_hash].append(item)
                except Exception as e:
                    self.log(f"Error hashing {item.name}: {e}")
        
        # Find duplicates
        duplicates = {k: v for k, v in hash_map.items() if len(v) > 1}
        
        if not duplicates:
            self.log("No duplicates found!")
            return []
        
        self.log(f"\nFound {len(duplicates)} sets of duplicate files:")
        for file_hash, files in duplicates.items():
            self.log(f"\nDuplicate set (hash: {file_hash[:8]}...):")
            for f in files:
                size = f.stat().st_size / 1024  # KB
                self.log(f"  - {f.relative_to(self.target_dir)} ({size:.2f} KB)")
        
        return duplicates
    
    def _get_file_hash(self, file_path, block_size=65536):
        """Calculate MD5 hash of a file."""
        hasher = hashlib.md5()
        with open(file_path, 'rb') as f:
            while chunk := f.read(block_size):
                hasher.update(chunk)
        return hasher.hexdigest()
    
    def remove_duplicates(self, keep_first=True):
        """Remove duplicate files, keeping only one copy."""
        duplicates = self.find_duplicates()
        
        if not duplicates:
            return
        
        removed_count = 0
        for files in duplicates.values():
            # Keep first or last file, remove the rest
            to_keep = files[0] if keep_first else files[-1]
            to_remove = files[1:] if keep_first else files[:-1]
            
            for file_path in to_remove:
                try:
                    if not self.dry_run:
                        file_path.unlink()
                    self.log(f"{'Would remove' if self.dry_run else 'Removed'}: {file_path.relative_to(self.target_dir)}")
                    removed_count += 1
                except Exception as e:
                    self.log(f"Error removing {file_path.name}: {e}")
        
        self.log(f"\n{'Would remove' if self.dry_run else 'Removed'} {removed_count} duplicate files")
    
    def get_stats(self):
        """Display statistics about the directory."""
        self.log(f"\nDirectory Statistics for: {self.target_dir}")
        
        total_size = 0
        file_count = 0
        type_stats = defaultdict(lambda: {'count': 0, 'size': 0})
        
        for item in self.target_dir.rglob('*'):
            if item.is_file() and item != self.log_file:
                file_count += 1
                size = item.stat().st_size
                total_size += size
                
                category = self.get_file_category(item)
                type_stats[category]['count'] += 1
                type_stats[category]['size'] += size
        
        self.log(f"Total files: {file_count}")
        self.log(f"Total size: {total_size / (1024**2):.2f} MB")
        self.log("\nBreakdown by type:")
        
        for category, stats in sorted(type_stats.items()):
            count = stats['count']
            size_mb = stats['size'] / (1024**2)
            self.log(f"  {category}: {count} files ({size_mb:.2f} MB)")


def main():
    parser = argparse.ArgumentParser(
        description='File Organization Tool - Organize, clean, and manage your files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Organize files in Downloads folder (dry run)
  python file_organizer.py organize ~/Downloads --dry-run
  
  # Actually organize files
  python file_organizer.py organize ~/Downloads
  
  # Find duplicates
  python file_organizer.py duplicates ~/Downloads
  
  # Remove duplicates
  python file_organizer.py remove-duplicates ~/Downloads --dry-run
  
  # Get directory statistics
  python file_organizer.py stats ~/Downloads
        """
    )
    
    parser.add_argument('command', choices=['organize', 'duplicates', 'remove-duplicates', 'stats'],
                       help='Command to execute')
    parser.add_argument('directory', help='Target directory to organize')
    parser.add_argument('--dry-run', action='store_true',
                       help='Preview changes without actually moving/deleting files')
    
    args = parser.parse_args()
    
    organizer = FileOrganizer(args.directory, dry_run=args.dry_run)
    
    if args.command == 'organize':
        organizer.organize_by_type()
    elif args.command == 'duplicates':
        organizer.find_duplicates()
    elif args.command == 'remove-duplicates':
        organizer.remove_duplicates()
    elif args.command == 'stats':
        organizer.get_stats()


if __name__ == '__main__':
    main()