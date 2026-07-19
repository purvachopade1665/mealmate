<?php
session_start();
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

// For now, no DB — just a simulated payment page
?>

<!DOCTYPE html>
<html>
<head>
    <title>Checkout – UPI Payment</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #f1faff;
            padding: 30px;
            text-align: center;
        }

        .box {
            background: white;
            max-width: 400px;
            margin: auto;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        }

        .upi {
            font-size: 18px;
            margin: 10px 0;
            color: #0077b6;
        }

        .qr {
            width: 200px;
            margin: 20px auto;
        }

        .btn {
            background: #52b788;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 25px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 20px;
        }

        .btn:hover {
            background: #40916c;
        }
    </style>
</head>
<body>

    <div class="box">
        <h2>Scan & Pay with UPI</h2>
        <p class="upi">UPI ID: <strong>canteen@upi</strong></p>

        <!-- QR Code image -->
        <img src="images/upi-qr.jpg" alt="UPI QR Code" class="qr">

        <form action="thankyou.php" method="post">
            <button class="btn" type="submit">I Have Paid ✅</button>
        </form>
    </div>

</body>
</html>
