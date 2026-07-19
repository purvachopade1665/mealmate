from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, Response
import sqlite3
import os
import json
import queue
import threading
import time
import csv
import io
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection, init_db

app = Flask(__name__)
app.secret_key = 'kkw_canteen_secret_key_super_secure_2026'

# Initialize DB if missing
if not os.path.exists(os.path.join(os.path.dirname(__file__), 'canteen.db')):
    init_db()

VALID_COLLEGES = ['Engineering', 'Pharmacy', 'Polytechnic']

COLLEGE_DEPARTMENTS = {
    'Engineering': [
        'Computer Engineering',
        'Information Technology',
        'Electronics & Telecommunication',
        'Mechanical Engineering',
        'Civil Engineering',
        'Electrical Engineering',
        'Chemical Engineering',
        'Robotics & Automation',
        'AI & Data Science'
    ],
    'Polytechnic': [
        'Computer Technology',
        'Information Technology',
        'Electronics & Telecommunication',
        'Mechanical Engineering',
        'Civil Engineering',
        'Electrical Engineering',
        'Chemical Engineering',
        'AI & Machine Learning'
    ],
    'Pharmacy': [
        'B. Pharmacy',
        'D. Pharmacy',
        'M. Pharmacy (Pharmaceutics)',
        'M. Pharmacy (Quality Assurance)',
        'M. Pharmacy (Pharmacology)'
    ]
}

# ── SSE Notification System ──
# A list of queues, one per connected admin client
_notification_listeners = []
_listeners_lock = threading.Lock()

# ── Per-order student SSE listeners: {order_id: [queue, ...]}
_order_listeners = {}
_order_listeners_lock = threading.Lock()

def _push_notification(data: dict):
    """Push a notification event to all connected admin SSE clients."""
    payload = json.dumps(data)
    with _listeners_lock:
        dead = []
        for q in _notification_listeners:
            try:
                q.put_nowait(payload)
            except Exception:
                dead.append(q)
        for q in dead:
            _notification_listeners.remove(q)

def _push_order_update(order_id: int, data: dict):
    """Push a status update to all student SSE clients watching a specific order."""
    payload = json.dumps(data)
    with _order_listeners_lock:
        listeners = _order_listeners.get(order_id, [])
        dead = []
        for q in listeners:
            try:
                q.put_nowait(payload)
            except Exception:
                dead.append(q)
        for q in dead:
            listeners.remove(q)

def _sse_stream(q):
    """Generator that yields SSE formatted messages from a queue."""
    # Send an initial heartbeat so the connection is established
    yield "data: {\"type\":\"connected\"}\n\n"
    while True:
        try:
            payload = q.get(timeout=25)
            yield f"data: {payload}\n\n"
        except queue.Empty:
            # Heartbeat to keep connection alive
            yield "data: {\"type\":\"ping\"}\n\n"

# ── Cart count for navbar badge ──
@app.context_processor
def inject_globals():
    count = sum(i.get('quantity', 0) for i in session.get('cart', {}).values())
    return dict(cart_count=count)

# ── Home ──
@app.route('/')
def index():
    conn = get_db_connection()
    featured = conn.execute("SELECT * FROM food_items ORDER BY RANDOM() LIMIT 6").fetchall()
    conn.close()
    return render_template('index.html', featured_items=featured)

# ── Register (Students only) ──
@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('menu'))
    if request.method == 'POST':
        name       = request.form.get('name', '').strip()
        email      = request.form.get('email', '').strip()
        password   = request.form.get('password', '')
        college    = request.form.get('college', '').strip()
        department = request.form.get('department', '').strip()

        if not all([name, email, password, college, department]):
            flash('Please fill in all fields including your college and department.', 'error')
            return redirect(url_for('register'))
        if college not in VALID_COLLEGES:
            flash('Please select a valid college.', 'error')
            return redirect(url_for('register'))
        if department not in COLLEGE_DEPARTMENTS.get(college, []):
            flash('Please select a valid department.', 'error')
            return redirect(url_for('register'))

        hashed = generate_password_hash(password)
        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO users (name, email, password, role, college, department) VALUES (?, ?, ?, 'user', ?, ?)",
                (name, email, hashed, college, department)
            )
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('This email address is already registered.', 'error')
        finally:
            conn.close()
    return render_template('register.html')

# ── Admin Setup (one-time route to create admin account) ──
@app.route('/admin/setup', methods=['GET', 'POST'])
def admin_setup():
    # Check if admin already exists — if so, block access
    conn = get_db_connection()
    existing = conn.execute("SELECT id FROM users WHERE role = 'admin' LIMIT 1").fetchone()
    conn.close()
    if existing:
        flash('Admin account already exists. Please login normally.', 'error')
        return redirect(url_for('login'))

    if request.method == 'POST':
        name     = request.form.get('name', '').strip()
        email    = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        secret   = request.form.get('secret_key', '')

        if secret != 'MEALMATE_ADMIN_2026':
            flash('Invalid secret key. Contact system administrator.', 'error')
            return render_template('admin_setup.html')

        if not all([name, email, password]):
            flash('Please fill in all fields.', 'error')
            return render_template('admin_setup.html')

        hashed = generate_password_hash(password)
        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO users (name, email, password, role, college, department) VALUES (?, ?, ?, 'admin', 'All Campuses', 'Administration')",
                (name, email, hashed)
            )
            conn.commit()
            flash('Admin account created successfully! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('This email is already registered.', 'error')
        finally:
            conn.close()

    return render_template('admin_setup.html')

# ── Login ──
@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('menu'))
    if request.method == 'POST':
        email    = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()
        if user and check_password_hash(user['password'], password):
            session.update({
                'user_id':    user['id'],
                'name':       user['name'],
                'email':      user['email'],
                'role':       user['role'],
                'college':    user['college'] or '',
                'department': user['department'] or '',
                'cart':       {}
            })
            flash(f"Welcome back, {user['name']}! 🎉", 'success')
            return redirect(url_for('admin') if user['role'] == 'admin' else url_for('menu'))
        flash('Invalid email or password.', 'error')
    return render_template('login.html')

# ── Logout ──
@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('index'))

# ── Google Login Simulation ──
@app.route('/login/google/simulate')
def google_simulate():
    # Fetch a few existing users from the database for quick-select
    conn = get_db_connection()
    users = conn.execute("SELECT name, email, role FROM users ORDER BY role DESC, created_at DESC LIMIT 5").fetchall()
    conn.close()
    return render_template('google_simulate.html', users=users)

@app.route('/login/google/callback', methods=['POST'])
def google_callback():
    email = request.form.get('email', '').strip().lower()
    name = request.form.get('name', '').strip()
    if not email or not name:
        flash('Invalid login request from Google.', 'error')
        return '<script>window.close();</script>'

    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    
    if not user:
        # Automatically register a new user
        import string
        import random
        random_pass = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
        hashed = generate_password_hash(random_pass)
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (name, email, password, role, college, department) VALUES (?, ?, ?, 'user', NULL, NULL)",
                (name, email, hashed)
            )
            conn.commit()
            user = conn.execute("SELECT * FROM users WHERE id = ?", (cursor.lastrowid,)).fetchone()
        except sqlite3.IntegrityError:
            flash('This email is already registered.', 'error')
            conn.close()
            return '<script>window.close();</script>'
            
    conn.close()

    session.update({
        'user_id':    user['id'],
        'name':       user['name'],
        'email':      user['email'],
        'role':       user['role'],
        'college':    user['college'] or '',
        'department': user['department'] or '',
        'cart':       {}
    })

    flash(f"Logged in with Google as {user['name']}! 🚀", 'success')

    return f"""
    <script>
        if (window.opener) {{
            window.opener.location.reload();
            window.close();
        }} else {{
            window.location.href = "/menu";
        }}
    </script>
    """

# ── Set / Change College & Department ──
@app.route('/set-college', methods=['POST'])
def set_college():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    college    = request.form.get('college', '').strip()
    department = request.form.get('department', '').strip()
    if college in VALID_COLLEGES and department in COLLEGE_DEPARTMENTS.get(college, []):
        session['college']    = college
        session['department'] = department
        conn = get_db_connection()
        conn.execute("UPDATE users SET college = ?, department = ? WHERE id = ?", (college, department, session['user_id']))
        conn.commit()
        conn.close()
        flash(f'Campus updated to {college} College, {department}.', 'success')
    else:
        flash('Invalid campus or department selection.', 'error')
    return redirect(request.referrer or url_for('index'))

# ── Menu ──
@app.route('/menu')
def menu():
    category     = request.args.get('category', '').strip()
    search_query = request.args.get('search', '').strip()
    conn = get_db_connection()

    rows = conn.execute("SELECT category, COUNT(*) as cnt FROM food_items GROUP BY category").fetchall()
    counts = {r['category']: r['cnt'] for r in rows}
    all_count = conn.execute("SELECT COUNT(*) FROM food_items").fetchone()[0]

    q = "SELECT * FROM food_items"
    params = []
    if category:
        q += " WHERE category = ?"
        params.append(category)
    if search_query and not category:
        q += " WHERE (name LIKE ? OR description LIKE ?)"
        params += [f'%{search_query}%', f'%{search_query}%']
    elif search_query and category:
        q += " AND (name LIKE ? OR description LIKE ?)"
        params += [f'%{search_query}%', f'%{search_query}%']

    food_items = conn.execute(q, params).fetchall()
    conn.close()
    return render_template('menu.html',
                           food_items=food_items,
                           active_category=category,
                           search_query=search_query,
                           counts=counts,
                           all_count=all_count)

# ── Add to Cart ──
@app.route('/cart/add', methods=['POST'])
def add_to_cart():
    if 'user_id' not in session:
        flash('Please login to add items to cart.', 'error')
        return redirect(url_for('login'))
    food_id = str(request.form.get('food_id', ''))
    conn = get_db_connection()
    item = conn.execute("SELECT * FROM food_items WHERE id = ?", (food_id,)).fetchone()
    conn.close()
    if item:
        cart = session.get('cart', {})
        if food_id in cart:
            cart[food_id]['quantity'] += 1
        else:
            cart[food_id] = {
                'name': item['name'], 'price': item['price'],
                'image': item['image'], 'quantity': 1
            }
        session['cart'] = cart
        flash(f"Added {item['name']} to cart! 🛒", 'success')
    return redirect(request.referrer or url_for('menu'))

# ── Remove from Cart ──
@app.route('/cart/remove', methods=['POST'])
def remove_from_cart():
    food_id = str(request.form.get('food_id', ''))
    cart = session.get('cart', {})
    if food_id in cart:
        name = cart.pop(food_id)['name']
        session['cart'] = cart
        flash(f"Removed {name} from cart.", 'success')
    return redirect(url_for('cart'))

# ── Update Quantity ──
@app.route('/cart/update', methods=['POST'])
def update_cart_quantity():
    food_id = str(request.form.get('food_id', ''))
    action  = request.form.get('action', '')
    cart = session.get('cart', {})
    if food_id in cart:
        if action == 'increase':
            cart[food_id]['quantity'] += 1
        elif action == 'decrease':
            cart[food_id]['quantity'] -= 1
            if cart[food_id]['quantity'] <= 0:
                cart.pop(food_id)
        session['cart'] = cart
    return redirect(url_for('cart'))

# ── Apply Coupon ──
@app.route('/cart/coupon/apply', methods=['POST'])
def apply_coupon():
    code = request.form.get('coupon_code', '').upper().strip()
    if not code:
        flash('Enter a coupon code.', 'error')
        return redirect(url_for('cart'))
    conn = get_db_connection()
    coupon = conn.execute("SELECT * FROM coupons WHERE UPPER(code) = ?", (code,)).fetchone()
    conn.close()
    if coupon:
        session['coupon_code']      = coupon['code']
        session['discount_percent'] = coupon['discount_percent']
        flash(f"🎉 Coupon '{coupon['code']}' applied — {coupon['discount_percent']}% off!", 'success')
    else:
        flash('Invalid or expired coupon code.', 'error')
    return redirect(url_for('cart'))

# ── Remove Coupon ──
@app.route('/cart/coupon/remove')
def remove_coupon():
    session.pop('coupon_code', None)
    session.pop('discount_percent', None)
    flash('Coupon removed.', 'success')
    return redirect(url_for('cart'))

# ── View Cart ──
@app.route('/cart')
def cart():
    if 'user_id' not in session:
        flash('Please login to view your cart.', 'error')
        return redirect(url_for('login'))
    cart_items = session.get('cart', {})
    subtotal   = sum(i['price'] * i['quantity'] for i in cart_items.values())
    discount   = (session.get('discount_percent', 0) / 100.0) * subtotal
    grand_total = max(0.0, subtotal - discount)
    return render_template('cart.html', cart=cart_items,
                           subtotal=subtotal, discount=discount, grand_total=grand_total)

# ── Checkout ──
@app.route('/checkout', methods=['POST'])
def checkout():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cart_items = session.get('cart', {})
    if not cart_items:
        flash('Your cart is empty.', 'error')
        return redirect(url_for('menu'))

    payment_method = request.form.get('payment_method', 'Cash')
    subtotal    = sum(i['price'] * i['quantity'] for i in cart_items.values())
    discount    = (session.get('discount_percent', 0) / 100.0) * subtotal
    grand_total = max(0.0, subtotal - discount)
    user_id     = session['user_id']
    college     = session.get('college', '')
    department  = session.get('department', '')
    student_name = session.get('name', 'Student')

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO orders (user_id, total_price, discount_applied, payment_method, payment_status, order_status, college, department) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (user_id, grand_total, discount, payment_method,
         'Paid' if payment_method == 'UPI' else 'Pending', 'Preparing', college, department)
    )
    order_id = cursor.lastrowid
    for food_id, item in cart_items.items():
        conn.execute(
            "INSERT INTO order_items (order_id, food_id, quantity, price) VALUES (?, ?, ?, ?)",
            (order_id, int(food_id), item['quantity'], item['price'])
        )
    conn.commit()
    conn.close()

    # ── Push real-time notification to admin ──
    items_summary = ', '.join(
        f"{v['name']} ×{v['quantity']}" for v in cart_items.values()
    )
    _push_notification({
        'type':        'new_order',
        'order_id':    order_id,
        'student':     student_name,
        'college':     college,
        'department':  department,
        'items':       items_summary,
        'total':       round(grand_total, 2),
        'payment':     payment_method,
        'time':        time.strftime('%I:%M %p')
    })

    session['cart'] = {}
    session.pop('coupon_code', None)
    session.pop('discount_percent', None)
    flash("Order placed! We're preparing your food. 🍳", 'success')
    return redirect(url_for('order_progress', order_id=order_id))

# ── Order Progress ──
@app.route('/order-progress/<int:order_id>')
def order_progress(order_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('order_progress.html', order_id=order_id)

# ── Student SSE: Stream order status updates ──
@app.route('/api/order/stream/<int:order_id>')
def order_stream(order_id):
    if 'user_id' not in session:
        return Response('Unauthorized', status=403)
    q = queue.Queue(maxsize=20)
    with _order_listeners_lock:
        if order_id not in _order_listeners:
            _order_listeners[order_id] = []
        _order_listeners[order_id].append(q)
    def generate():
        try:
            yield from _sse_stream(q)
        finally:
            with _order_listeners_lock:
                try:
                    _order_listeners.get(order_id, []).remove(q)
                except ValueError:
                    pass
    return Response(generate(), mimetype='text/event-stream',
        headers={'Cache-Control':'no-cache','X-Accel-Buffering':'no','Connection':'keep-alive'})

# ── Student API: Poll order status ──
@app.route('/api/order/status/<int:order_id>')
def api_order_status(order_id):
    if 'user_id' not in session:
        return jsonify(error='Unauthorized'), 403
    conn = get_db_connection()
    row = conn.execute("SELECT order_status, order_date FROM orders WHERE id = ?", (order_id,)).fetchone()
    conn.close()
    if not row:
        return jsonify(error='Not found'), 404
    return jsonify(status=row['order_status'], order_date=row['order_date'])

# ── Mark Order Ready (legacy AJAX kept for compatibility) ──
@app.route('/order-ready/<int:order_id>', methods=['POST'])
def update_order_status_ready(order_id):
    conn = get_db_connection()
    conn.execute("UPDATE orders SET order_status = 'Ready' WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    _push_order_update(order_id, {'type': 'status_update', 'status': 'Ready'})
    return jsonify(success=True)

# ── My Orders ──
@app.route('/my-orders')
def my_orders():
    if 'user_id' not in session:
        flash('Please login to view orders.', 'error')
        return redirect(url_for('login'))
    conn = get_db_connection()
    orders_rows = conn.execute(
        "SELECT * FROM orders WHERE user_id = ? ORDER BY order_date DESC",
        (session['user_id'],)
    ).fetchall()
    orders = []
    for row in orders_rows:
        d = dict(row)
        d['items'] = [dict(i) for i in conn.execute(
            "SELECT oi.*, fi.name FROM order_items oi JOIN food_items fi ON oi.food_id = fi.id WHERE oi.order_id = ?",
            (row['id'],)
        ).fetchall()]
        orders.append(d)
    conn.close()
    return render_template('my_orders.html', orders=orders)

# ── Feedback ──
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if 'user_id' not in session:
        flash('Please login to submit feedback.', 'error')
        return redirect(url_for('login'))
    if request.method == 'POST':
        text   = request.form.get('feedback_text', '').strip()
        rating = int(request.form.get('rating', 5))
        if not text:
            flash('Please write your feedback.', 'error')
            return redirect(url_for('feedback'))
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO feedback (user_id, feedback_text, rating, college, department) VALUES (?, ?, ?, ?, ?)",
            (session['user_id'], text, rating, session.get('college'), session.get('department'))
        )
        conn.commit()
        conn.close()
        flash('Thank you for your feedback! 🙏', 'success')
        return redirect(url_for('menu'))
    return render_template('feedback.html')

# ── SSE Notification Stream ──
@app.route('/api/notifications/stream')
def notification_stream():
    q = queue.Queue(maxsize=50)
    with _listeners_lock:
        _notification_listeners.append(q)
    def generate():
        try:
            yield from _sse_stream(q)
        finally:
            with _listeners_lock:
                try:
                    _notification_listeners.remove(q)
                except ValueError:
                    pass
    return Response(
        generate(),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'X-Accel-Buffering': 'no',
            'Connection': 'keep-alive'
        }
    )

# ── API: Get latest orders ──
@app.route('/api/admin/orders/latest')
def api_latest_orders():
    since_id = request.args.get('since', 0, type=int)
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT o.id, o.order_date, o.total_price, o.order_status, o.payment_status, o.college, o.department, o.payment_method, u.name as student_name "
        "FROM orders o JOIN users u ON o.user_id=u.id WHERE o.id > ? ORDER BY o.id ASC LIMIT 20",
        (since_id,)
    ).fetchall()
    orders = []
    for r in rows:
        d = dict(r)
        # Fetch items
        items_rows = conn.execute(
            "SELECT oi.quantity, fi.name FROM order_items oi JOIN food_items fi ON oi.food_id = fi.id WHERE oi.order_id = ?",
            (d['id'],)
        ).fetchall()
        items_str = ', '.join(f"{i['name']} ×{i['quantity']}" for i in items_rows)
        d['items'] = items_str
        d['total'] = round(d['total_price'], 2)
        d['student'] = d['student_name']
        d['order_id'] = d['id']
        d['payment'] = d['payment_method']
        d['time'] = d['order_date'][11:16]
        orders.append(d)
    conn.close()
    return jsonify(orders=orders)


# ── Admin Dashboard ──
@app.route('/admin')
def admin():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required.', 'error')
        return redirect(url_for('index'))
    conn = get_db_connection()
    total_orders  = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    rev_row       = conn.execute("SELECT SUM(total_price) FROM orders WHERE order_status='Completed' OR payment_status='Paid'").fetchone()[0]
    total_revenue = rev_row or 0.0
    total_foods   = conn.execute("SELECT COUNT(*) FROM food_items").fetchone()[0]
    total_fb      = conn.execute("SELECT COUNT(*) FROM feedback").fetchone()[0]
    stats = dict(total_orders=total_orders, total_revenue=total_revenue,
                 total_foods=total_foods, total_feedback=total_fb)

    orders_rows = conn.execute(
        "SELECT o.*, u.name, u.email, o.college, o.department FROM orders o JOIN users u ON o.user_id=u.id ORDER BY o.order_date DESC"
    ).fetchall()
    orders = []
    for row in orders_rows:
        d = dict(row)
        d['items'] = [dict(i) for i in conn.execute(
            "SELECT oi.*, fi.name FROM order_items oi JOIN food_items fi ON oi.food_id=fi.id WHERE oi.order_id=?",
            (row['id'],)
        ).fetchall()]
        orders.append(d)

    coupons   = conn.execute("SELECT * FROM coupons ORDER BY expiry_date DESC").fetchall()
    feedbacks = conn.execute(
        "SELECT f.*, u.name, u.email, f.college, f.department FROM feedback f JOIN users u ON f.user_id=u.id ORDER BY f.created_at DESC"
    ).fetchall()
    conn.close()
    return render_template('admin.html', stats=stats, orders=orders,
                           coupons=coupons, feedbacks=feedbacks)

# ── Admin: Update Order Status (supports both AJAX + form POST) ──
@app.route('/admin/order/status', methods=['POST'])
def admin_update_status():
    if session.get('role') != 'admin':
        if request.is_json or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify(error='Unauthorized'), 403
        return redirect(url_for('index'))
    order_id = request.form.get('order_id') or (request.json or {}).get('order_id')
    status   = request.form.get('status') or (request.json or {}).get('status')
    if not order_id or not status:
        return jsonify(error='Missing params'), 400
    order_id = int(order_id)
    conn = get_db_connection()
    conn.execute("UPDATE orders SET order_status = ? WHERE id = ?", (status, order_id))
    if status in ('Completed', 'Delivered'):
        conn.execute("UPDATE orders SET payment_status = 'Paid' WHERE id = ?", (order_id,))
    conn.commit()
    conn.close()
    # Push real-time update to the student watching this order
    _push_order_update(order_id, {'type': 'status_update', 'status': status, 'order_id': order_id})
    # Fetch student name for admin notification
    conn2 = get_db_connection()
    row = conn2.execute(
        "SELECT u.name, o.total_price, o.college, o.department FROM orders o JOIN users u ON o.user_id=u.id WHERE o.id=?",
        (order_id,)
    ).fetchone()
    conn2.close()
    if row and status in ('Ready', 'Delivered'):
        _push_notification({
            'type': 'order_delivered' if status == 'Delivered' else 'order_ready',
            'order_id': order_id,
            'student': row['name'],
            'college': row['college'] or '',
            'department': row['department'] or '',
            'total': round(row['total_price'], 2),
            'status': status,
            'time': time.strftime('%I:%M %p')
        })
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
    if is_ajax:
        return jsonify(success=True, status=status)
    flash(f'Order #{order_id} updated to {status}.', 'success')
    return redirect(url_for('admin'))

# ── Admin: Export Orders as CSV ──
@app.route('/admin/export/orders')
def admin_export_orders():
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT o.id, u.name, u.email, o.college, o.department, o.total_price, o.discount_applied, "
        "o.payment_method, o.payment_status, o.order_status, o.order_date "
        "FROM orders o JOIN users u ON o.user_id=u.id ORDER BY o.order_date DESC"
    ).fetchall()
    conn.close()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Order ID','Student Name','Email','College','Department','Total (₹)','Discount (₹)','Payment','Pay Status','Order Status','Date'])
    for r in rows:
        writer.writerow([r['id'], r['name'], r['email'], r['college'], r['department'],
                         f"{r['total_price']:.2f}", f"{r['discount_applied']:.2f}",
                         r['payment_method'], r['payment_status'], r['order_status'], r['order_date']])
    output.seek(0)
    return Response(output.getvalue(), mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=mealmate_orders.csv'})

# ── Admin: Add Food ──
@app.route('/admin/food/add', methods=['POST'])
def admin_add_food():
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
    name  = request.form.get('name', '').strip()
    cat   = request.form.get('category', '')
    price = float(request.form.get('price', 0))
    image = request.form.get('image', '').strip()
    desc  = request.form.get('description', '').strip()
    if not all([name, cat, price, image, desc]):
        flash('Fill in all food item fields.', 'error')
        return redirect(url_for('admin'))
    conn = get_db_connection()
    conn.execute("INSERT INTO food_items (name, category, price, image, description) VALUES (?,?,?,?,?)",
                 (name, cat, price, image, desc))
    conn.commit()
    conn.close()
    flash(f'"{name}" added to menu!', 'success')
    return redirect(url_for('admin'))

# ── Admin: Add Coupon ──
@app.route('/admin/coupon/add', methods=['POST'])
def admin_add_coupon():
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
    code     = request.form.get('code', '').upper().strip()
    discount = int(request.form.get('discount_percent', 0))
    expiry   = request.form.get('expiry_date', '')
    if not all([code, discount, expiry]):
        flash('Fill in all coupon fields.', 'error')
        return redirect(url_for('admin'))
    conn = get_db_connection()
    try:
        conn.execute("INSERT INTO coupons (code, discount_percent, expiry_date) VALUES (?,?,?)",
                     (code, discount, expiry))
        conn.commit()
        flash(f"Coupon '{code}' created!", 'success')
    except sqlite3.IntegrityError:
        flash(f"Coupon code '{code}' already exists.", 'error')
    finally:
        conn.close()
    return redirect(url_for('admin'))

# ── API: Departments ──
@app.route('/api/departments/<college>')
def get_departments(college):
    depts = COLLEGE_DEPARTMENTS.get(college, [])
    return jsonify(departments=depts)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
