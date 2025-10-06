#!/usr/bin/env python
"""
Database Backup Script for Travelify Backend
"""
import os
import sys
import django
import subprocess
import gzip
import shutil
from datetime import datetime
from pathlib import Path

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelify.settings.production')
django.setup()

from django.conf import settings
from django.core.management import execute_from_command_line


def create_backup_directory():
    """Create backup directory if it doesn't exist"""
    backup_dir = Path('backups')
    backup_dir.mkdir(exist_ok=True)
    return backup_dir


def get_database_config():
    """Get database configuration from Django settings"""
    db_config = settings.DATABASES['default']
    return {
        'engine': db_config['ENGINE'],
        'name': db_config['NAME'],
        'user': db_config.get('USER', ''),
        'password': db_config.get('PASSWORD', ''),
        'host': db_config.get('HOST', 'localhost'),
        'port': db_config.get('PORT', '5432'),
    }


def backup_postgresql(db_config, backup_file):
    """Backup PostgreSQL database"""
    try:
        env = os.environ.copy()
        if db_config['password']:
            env['PGPASSWORD'] = db_config['password']
        
        cmd = [
            'pg_dump',
            '-h', db_config['host'],
            '-p', str(db_config['port']),
            '-U', db_config['user'],
            '-d', db_config['name'],
            '-f', str(backup_file),
            '--verbose'
        ]
        
        result = subprocess.run(cmd, env=env, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ PostgreSQL backup created: {backup_file}")
            return True
        else:
            print(f"❌ PostgreSQL backup failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error during PostgreSQL backup: {e}")
        return False


def backup_sqlite(db_config, backup_file):
    """Backup SQLite database"""
    try:
        db_path = Path(db_config['name'])
        if db_path.exists():
            shutil.copy2(db_path, backup_file)
            print(f"✅ SQLite backup created: {backup_file}")
            return True
        else:
            print(f"❌ SQLite database not found: {db_path}")
            return False
    except Exception as e:
        print(f"❌ Error during SQLite backup: {e}")
        return False


def compress_backup(backup_file):
    """Compress backup file using gzip"""
    try:
        compressed_file = f"{backup_file}.gz"
        
        with open(backup_file, 'rb') as f_in:
            with gzip.open(compressed_file, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        
        # Remove original file
        os.remove(backup_file)
        
        print(f"✅ Backup compressed: {compressed_file}")
        return compressed_file
        
    except Exception as e:
        print(f"❌ Error compressing backup: {e}")
        return backup_file


def cleanup_old_backups(backup_dir, keep_days=7):
    """Remove backup files older than specified days"""
    try:
        import time
        current_time = time.time()
        cutoff_time = current_time - (keep_days * 24 * 60 * 60)
        
        removed_count = 0
        for backup_file in backup_dir.glob('*.gz'):
            if backup_file.stat().st_mtime < cutoff_time:
                backup_file.unlink()
                removed_count += 1
                print(f"🗑️  Removed old backup: {backup_file.name}")
        
        if removed_count > 0:
            print(f"✅ Cleaned up {removed_count} old backup files")
        else:
            print("✅ No old backup files to clean up")
            
    except Exception as e:
        print(f"❌ Error during cleanup: {e}")


def main():
    """Main backup function"""
    print("🚀 Starting Travelify Database Backup...")
    print("=" * 50)
    
    # Create backup directory
    backup_dir = create_backup_directory()
    
    # Get database configuration
    db_config = get_database_config()
    
    # Generate backup filename with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_filename = f"travelify_backup_{timestamp}.sql"
    backup_file = backup_dir / backup_filename
    
    print(f"📁 Backup directory: {backup_dir.absolute()}")
    print(f"📄 Backup file: {backup_filename}")
    
    # Perform backup based on database engine
    success = False
    if 'postgresql' in db_config['engine']:
        success = backup_postgresql(db_config, backup_file)
    elif 'sqlite' in db_config['engine']:
        backup_filename = f"travelify_backup_{timestamp}.db"
        backup_file = backup_dir / backup_filename
        success = backup_sqlite(db_config, backup_file)
    else:
        print(f"❌ Unsupported database engine: {db_config['engine']}")
        sys.exit(1)
    
    if not success:
        print("❌ Backup failed!")
        sys.exit(1)
    
    # Compress backup
    compressed_file = compress_backup(backup_file)
    
    # Get file size
    file_size = Path(compressed_file).stat().st_size / (1024 * 1024)  # MB
    print(f"📊 Backup size: {file_size:.2f} MB")
    
    # Cleanup old backups
    cleanup_old_backups(backup_dir)
    
    print("=" * 50)
    print("🎉 Database backup completed successfully!")
    print(f"📁 Backup location: {Path(compressed_file).absolute()}")


if __name__ == '__main__':
    main()
