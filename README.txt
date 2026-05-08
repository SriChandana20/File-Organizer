Project: Automatic File Organizer

This script organizes files in my Downloads folder by type (Images, Documents, Videos, etc.) and renames them using a timestamp-based format.

How it works:
- Scans all files in the folder
- Identifies file type based on extension
- Moves files into respective folders
- Renames files to avoid confusion

AI Usage:
I used ChatGPT to generate the basic script structure and file handling logic. I modified folder paths, added categories, and tested it with my own files.

What's working:
- Files are correctly grouped and renamed
- Automatically creates folders if they don't exist

What's not perfect:
- Duplicate handling can still be improved
- Limited file type categories for now

How to run:
1. Update folder path in the script
2. Run: python file_organizer.py