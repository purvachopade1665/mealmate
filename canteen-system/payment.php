<?php
session_start();
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>Payment – Canteen</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #f0fff0;
            text-align: center;
            padding: 50px;
        }

        h2 {
            color: #0077b6;
        }

        img {
            width: 250px;
            margin: 20px 0;
            border: 4px solid #ddd;
            border-radius: 10px;
        }

        .note {
            color: #555;
            font-size: 16px;
            margin-top: 10px;
        }

        .btn {
            display: inline-block;
            background: #52b788;
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 30px;
            margin-top: 30px;
            font-size: 16px;
        }

        .btn:hover {
            background: #40916c;
        }
    </style>
</head>
<body>

    <h2>Scan & Pay with UPI</h2>
    <img src="uploads/upi-qr.png" alt="UPI QR Code">

    <div class="note">UPI ID: <strong>canteen@upi</strong> <br>(for demo only)</div>

    <a href="thankyou.php" class="btn">✔️ I Have Paid</a>

</body>
</html>
