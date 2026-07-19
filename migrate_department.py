import sqlite3

conn = sqlite3.connect('canteen.db')

# Add department column to users if not exists
try:
    conn.execute('ALTER TABLE users ADD COLUMN department TEXT DEFAULT NULL')
    print('Added department column to users')
except Exception as e:
    print(f'users.department: {e}')

# Add department column to orders if not exists
try:
    conn.execute('ALTER TABLE orders ADD COLUMN department TEXT DEFAULT NULL')
    print('Added department column to orders')
except Exception as e:
    print(f'orders.department: {e}')

# Add department column to feedback if not exists
try:
    conn.execute('ALTER TABLE feedback ADD COLUMN department TEXT DEFAULT NULL')
    print('Added department column to feedback')
except Exception as e:
    print(f'feedback.department: {e}')

conn.commit()
conn.close()
print('Department columns migration complete!')
