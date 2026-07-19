<?php
session_start();
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$conn = new mysqli("localhost", "root", "", "canteen_db");

$total = 0;
$discount = 0;
$paymentSuccess = false;

if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['payment_method'])) {
    // Sanitize payment method input
    $payment_method = mysqli_real_escape_string($conn, $_POST['payment_method']);
    
    // Process the payment
    if ($payment_method) {
        $paymentSuccess = true;
        $_SESSION['cart'] = []; // Clear cart after payment
        unset($_SESSION['coupon']); // Clear coupon after payment
    }
}

// Handle Coupon Validation
if (isset($_POST['coupon_code']) && !empty($_POST['coupon_code'])) {
    $coupon_code = strtoupper(trim($_POST['coupon_code']));  // Convert to uppercase and trim spaces
    
    // Sanitize coupon code to prevent SQL injection
    $coupon_code = mysqli_real_escape_string($conn, $coupon_code);

    // Query to check if the coupon code exists and is valid
    $query = "SELECT * FROM coupons WHERE UPPER(code) = '$coupon_code'"; // Case-insensitive query
    $result = $conn->query($query);

    if ($result->num_rows > 0) {
        // Coupon found
        $row = $result->fetch_assoc();
        $discount = round(($row['discount_percent'] / 100) * $total);
        $_SESSION['coupon'] = $coupon_code; // Store the applied coupon in session
        echo "<p style='color: green;'>Coupon <strong>$coupon_code</strong> applied: -₹$discount</p>";
    } else {
        // Coupon not found
        echo "<p style='color: red;'>Coupon code not found. Please check the code or try another.</p>";
    }
}

?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Cart</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #dff6ff, #b3e0ff);
            margin: 0;
            padding: 0;
            text-align: center;
        }

        .container {
            margin: 50px auto;
            width: 90%;
            max-width: 500px;
            background: #ffffffdd;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        }

        h2 {
            color: #003f5c;
            margin-bottom: 20px;
        }

        .cart-items {
            text-align: left;
            margin: 20px 0;
        }

        .cart-items p {
            margin: 8px 0;
            font-size: 16px;
        }

        .total {
            font-weight: bold;
            font-size: 20px;
            color: #003f5c;
            margin: 20px 0;
        }

        .pay-section {
            margin-top: 30px;
        }

        select, .btn, input[type=text] {
            padding: 10px 20px;
            margin-top: 15px;
            font-size: 16px;
            border: none;
            border-radius: 8px;
            outline: none;
        }

        .btn {
            background-color: #0077b6;
            color: white;
            cursor: pointer;
        }

        .btn:hover {
            background-color: #005f8f;
        }

        .success-msg {
            margin-top: 20px;
            background: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 10px;
            font-weight: bold;
        }

        .back {
            display: inline-block;
            margin-bottom: 20px;
            background: #ccc;
            padding: 8px 16px;
            border-radius: 8px;
            text-decoration: none;
            color: black;
        }

        .next-btn {
            display: inline-block;
            margin-top: 20px;
            padding: 12px 24px;
            background: #28a745;
            color: white;
            font-weight: bold;
            border-radius: 10px;
            text-decoration: none;
        }

        .next-btn:hover {
            background: #218838;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>Your Cart 🛒</h2>
    <a href="menu.php" class="back">⬅ Back to Menu</a>

    <div class="cart-items">
        <?php
        if (!empty($_SESSION['cart'])) {
            foreach ($_SESSION['cart'] as $food_id => $item) {
                $res = $conn->query("SELECT * FROM food_items WHERE id = $food_id");
                $food = $res->fetch_assoc();
                $item_total = $food['price'] * $item['quantity'];
                $total += $item_total;
                echo "<p>{$food['name']} × {$item['quantity']} = ₹{$item_total}</p>";
            }

            if (isset($_SESSION['coupon'])) {
                $code = mysqli_real_escape_string($conn, $_SESSION['coupon']);
                $result = $conn->query("SELECT * FROM coupons WHERE code = '$code'");
                if ($row = $result->fetch_assoc()) {
                    $discount = round(($row['discount_percent'] / 100) * $total);
                    echo "<p style='color: green;'>Coupon <strong>$code</strong> applied: -₹$discount</p>";
                }
            }
        } else {
            echo "<p>Your cart is empty.</p>";
        }
        ?>
    </div>

    <div class="total">Total Bill: ₹<?= ($total - $discount) ?></div>

    <?php if (!$paymentSuccess && $total > 0): ?>
        <div class="pay-section">
            <h3>Apply Coupon</h3>
            <form method="POST">
                <input type="text" name="coupon_code" placeholder="Enter Coupon Code">
                <button type="submit" class="btn">Apply</button>
            </form>

            <h3>Select Payment Method</h3>
            <form method="POST">
                <select name="payment_method" required>
                    <option value="">-- Choose Payment --</option>
                    <option value="upi">UPI</option>
                    <option value="cash">Cash</option>
                </select><br>
                <button type="submit" class="btn">Pay Now</button>
            </form>
        </div>
    <?php endif; ?>

    <?php if ($paymentSuccess): ?>
        <div class="success-msg">
            ✅ Payment Successful!
        </div>
        <a href="order_preparing.php" class="next-btn">Go to Order Preparing</a>
    <?php endif; ?>
</div>

</body>
</html>








