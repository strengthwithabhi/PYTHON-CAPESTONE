# Campus Lost & Found Management System

A Python command-line application designed to help campus students and staff report, track, update, and recover lost or found items using persistent JSON storage.

## Features
- **Report Lost/Found Items:** Log item details with auto-generated unique Report IDs.
- **View All Reports:** Display all recorded items along with their current status (`Pending` or `Returned`).
- **Search Items:** Filter records quickly by item name or category.
- **Update Details:** Edit item name, location, or description using its Report ID.
- **Mark as Returned:** Update item status once claimed by its owner.
- **Delete Reports:** Remove outdated or invalid entries.
- **View Statistics:** Summary of total, lost, found, returned, and pending items.

## How to Run
1. Make sure Python 3 is installed on your system.
2. Run the program in your terminal:
   ```bash
   python CODE.PY
   ```
3. All records are automatically saved in `lost_found.json`.
4.
