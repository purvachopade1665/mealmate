import sqlite3
import os
from werkzeug.security import generate_password_hash

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'canteen.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'user',
        college TEXT DEFAULT NULL,
        department TEXT DEFAULT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Create Food Items table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS food_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        price REAL NOT NULL,
        image TEXT,
        category TEXT DEFAULT 'General',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Create Coupons table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS coupons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT NOT NULL UNIQUE,
        discount_percent INTEGER NOT NULL,
        expiry_date TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Create Orders table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        total_price REAL NOT NULL,
        discount_applied REAL DEFAULT 0.0,
        payment_method TEXT NOT NULL,
        payment_status TEXT DEFAULT 'Pending',
        order_status TEXT DEFAULT 'Preparing',
        college TEXT DEFAULT NULL,
        department TEXT DEFAULT NULL,
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    ''')
    
    # Create Order Items table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS order_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER NOT NULL,
        food_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
        FOREIGN KEY (food_id) REFERENCES food_items(id) ON DELETE CASCADE
    )
    ''')
    
    # Create Feedback table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        feedback_text TEXT NOT NULL,
        rating INTEGER DEFAULT 5,
        college TEXT DEFAULT NULL,
        department TEXT DEFAULT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    ''')
    
    # Seed initial data if tables are empty
    # Check if admin user exists
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        # Seed an admin and a regular demo user
        admin_pass = generate_password_hash('admin123')
        user_pass = generate_password_hash('user123')
        cursor.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
                       ('System Admin', 'admin@canteen.com', admin_pass, 'admin'))
        cursor.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
                       ('John Doe', 'john@gmail.com', user_pass, 'user'))
        print("seeded default users (admin@canteen.com / admin123, john@gmail.com / user123)")

    # Check if food items exist
    cursor.execute("SELECT COUNT(*) FROM food_items")
    if cursor.fetchone()[0] == 0:
        foods = [
            # Snacks
            ('Crispy Paneer Burger', 'Spicy paneer patty with lettuce, tomatoes, and house sauce in toasted buns.', 99.00, 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500&auto=format&fit=crop&q=60', 'Snacks'),
            ('Masala Veg Sandwich', 'Grilled double-decker sandwich loaded with fresh veggies, green chutney, and cheese.', 65.00, 'https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=500&auto=format&fit=crop&q=60', 'Snacks'),
            ('Samosa (Plate of 2)', 'Crispy golden pastry shells stuffed with potato masala. Served with tamarind chutney.', 30.00, 'https://images.unsplash.com/photo-1601050690597-df056fb4ce78?w=500&auto=format&fit=crop&q=60', 'Snacks'),
            ('Cheese French Fries', 'Golden French fries sprinkled with peri peri seasoning and warm cheddar cheese sauce.', 80.00, 'https://images.unsplash.com/photo-1576107232684-1279f390859f?w=500&auto=format&fit=crop&q=60', 'Snacks'),
            
            # Meals
            ('Paneer Butter Masala Combo', 'Rich, creamy paneer gravy served with 2 Butter Rotis and Jeera Rice.', 150.00, 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=500&auto=format&fit=crop&q=60', 'Meals'),
            ('Cheese Margherita Pizza', 'Freshly baked thin-crust pizza loaded with Mozzarella cheese and basil leaves.', 180.00, 'https://images.unsplash.com/photo-1604068549290-dea0e4a305ca?w=500&auto=format&fit=crop&q=60', 'Meals'),
            ('Veg Hakka Noodles', 'Stir-fried noodles tossed with crunchy carrots, cabbage, capsicum, and soya sauce.', 110.00, 'https://images.unsplash.com/photo-1585032226651-759b368d7246?w=500&auto=format&fit=crop&q=60', 'Meals'),
            
            # Drinks
            ('Cold Coffee with Ice Cream', 'Creamy brewed coffee blended with milk, dark chocolate sauce, and vanilla scoop.', 60.00, 'https://images.unsplash.com/photo-1517701604599-bb29b565090c?w=500&auto=format&fit=crop&q=60', 'Drinks'),
            ('Masala Chai', 'Traditional hot Indian milk tea infused with cardamom, ginger, and spices.', 15.00, 'https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=500&auto=format&fit=crop&q=60', 'Drinks'),
            ('Lemon Mint Cooler', 'Chilled lemonade infused with fresh mint leaves and black salt.', 40.00, 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?w=500&auto=format&fit=crop&q=60', 'Drinks'),
            
            # Desserts
            ('Hot Sizzling Brownie', 'Warm fudge brownie served on a hot sizzler plate with vanilla ice cream and hot fudge.', 120.00, 'https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=500&auto=format&fit=crop&q=60', 'Desserts'),
            ('Gulab Jamun (2 Pcs)', 'Soft melt-in-the-mouth milk solid balls soaked in sweet cardamom sugar syrup.', 40.00, 'https://images.unsplash.com/photo-1622319178977-ac3e734c264b?w=500&auto=format&fit=crop&q=60', 'Desserts')
        ]
        cursor.executemany("INSERT INTO food_items (name, description, price, image, category) VALUES (?, ?, ?, ?, ?)", foods)
        print("seeded default menu items")
        
    # Check if coupons exist
    cursor.execute("SELECT COUNT(*) FROM coupons")
    if cursor.fetchone()[0] == 0:
        coupons = [
            ('WELCOME10', 10, '2027-12-31'),
            ('FOODIE20', 20, '2027-12-31'),
            ('HALFPRICE50', 50, '2027-12-31')
        ]
        cursor.executemany("INSERT INTO coupons (code, discount_percent, expiry_date) VALUES (?, ?, ?)", coupons)
        print("seeded default coupons")

    conn.commit()
    conn.close()
    print("Database initialised successfully!")

if __name__ == '__main__':
    init_db()
