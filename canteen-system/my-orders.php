<?php
session_start();
$conn = new mysqli("localhost", "root", "", "canteen_db");

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$user_id = $_SESSION['user_id'];

// Fetch all orders by the user
$orders = $conn->query("SELECT * FROM orders WHERE user_id = $user_id ORDER BY order_date DESC");
?>

<!DOCTYPE html>
<html>
<head>
    <title>My Orders</title>
    <style>
        body {
            font-family: Arial;
            background-color: #e0f7fa;
            padding: 0;
            margin: 0;
        }
        .top-bar {
            background-color: #00796b;
            color: white;
            padding: 10px 20px;
            display: flex;
            justify-content: space-between;
        }
        .top-bar a {
            color: white;
            text-decoration: none;
            margin-left: 15px;
        }
        h2 {
            text-align: center;
            margin-top: 20px;
            color: #00796b;
        }
        .orders-container {
            max-width: 900px;
            margin: auto;
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .order-box {
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 1px solid #ccc;
        }
        .order-box h4 {
            margin: 0 0 10px;
            color: #00796b;
        }
        .order-box ul {
            list-style: none;
            padding: 0;
        }
        .order-box ul li {
            margin-bottom: 5px;
        }
        .empty {
            text-align: center;
            color: gray;
        }
    </style>
</head>
<body>

<div class="top-bar">
    <div><strong>🍽 College Canteen</strong></div>
    <div>
        <a href="index.php">🏠 Home</a>
        <a href="cart.php">🛒 Cart</a>
        <a href="logout.php">Logout</a>
    </div>
</div>

<h2>📋 My Orders</h2>

<div class="orders-container">
<?php if ($orders->num_rows === 0) { ?>
    <p class="empty">You haven't placed any orders yet.</p>
<?php } else { 
    while ($order = $orders->fetch_assoc()) {
        $order_id = $order['id'];
        $order_date = $order['order_date'];
        $total = $order['total_price'];

        $items = $conn->query("SELECT oi.*, fi.name FROM order_items oi 
                               JOIN food_items fi ON oi.food_id = fi.id 
                               WHERE oi.order_id = $order_id");
?>
    <div class="order-box">
        <h4>🧾 Order #<?php echo $order_id; ?> | 📅 <?php echo $order_date; ?></h4>
        <ul>
            <?php while ($item = $items->fetch_assoc()) { ?>
                <li><?php echo $item['name']; ?> × <?php echo $item['quantity']; ?> — ₹<?php echo $item['price']; ?></li>
            <?php } ?>
        </ul>
        <strong>Total: ₹<?php echo number_format($total, 2); ?></strong>
    </div>
<?php 
    } 
} 
?>
</div>

</body>
</html>
