<?php
session_start();
$conn = new mysqli("localhost", "root", "", "canteen_db");

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$cart = $_SESSION['cart'] ?? [];

if (empty($cart)) {
    echo "❌ Your cart is empty!";
    exit;
}

$total = 0;
foreach ($cart as $item) {
    $total += $item['price'] * $item['quantity'];
}

// Insert into orders table
$user_id = $_SESSION['user_id'];
$conn->query("INSERT INTO orders (user_id, total_price) VALUES ($user_id, $total)");
$order_id = $conn->insert_id;

// Insert each item into order_items table
foreach ($cart as $item) {
    $food_id = $item['id'];
    $quantity = $item['quantity'];
    $price = $item['price'];
    $conn->query("INSERT INTO order_items (order_id, food_id, quantity, price) 
                  VALUES ($order_id, $food_id, $quantity, $price)");
}

// Clear cart
unset($_SESSION['cart']);
?>

<!DOCTYPE html>
<html>
<head>
    <title>Order Placed</title>
    <style>
        body {
            font-family: Arial;
            background-color: #e0f7fa;
            text-align: center;
            padding-top: 80px;
        }
        .success-box {
            background-color: white;
            max-width: 500px;
            margin: auto;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .success-box h2 {
            color: #00796b;
        }
        .success-box a {
            display: inline-block;
            margin-top: 20px;
            padding: 10px 18px;
            background-color: #00796b;
            color: white;
            text-decoration: none;
            border-radius: 8px;
        }
    </style>
</head>
<body>

<div class="success-box">
    <h2>🎉 Order Placed Successfully!</h2>
    <p>Thank you for ordering from the college canteen 😊</p>
    <a href="index.php">🍴 Back to Menu</a>
</div>

</body>
</html>
