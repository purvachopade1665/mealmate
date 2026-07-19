import sqlite3

conn = sqlite3.connect('canteen.db')

# Add college column to users if not exists
try:
    conn.execute('ALTER TABLE users ADD COLUMN college TEXT DEFAULT NULL')
    print('Added college column to users')
except Exception as e:
    print(f'users.college: {e}')

# Add college column to orders if not exists
try:
    conn.execute('ALTER TABLE orders ADD COLUMN college TEXT DEFAULT NULL')
    print('Added college column to orders')
except Exception as e:
    print(f'orders.college: {e}')

# Add college column to feedback if not exists
try:
    conn.execute('ALTER TABLE feedback ADD COLUMN college TEXT DEFAULT NULL')
    print('Added college column to feedback')
except Exception as e:
    print(f'feedback.college: {e}')

# Update demo users
conn.execute("UPDATE users SET college='Engineering' WHERE email='john@gmail.com'")
print('Updated demo student college to Engineering')

conn.commit()
conn.close()
print('Migration complete!')
