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
    <title>Order Preparing</title>
    <style>
        body {
            background: linear-gradient(135deg, #caf0f8, #e0f7fa);
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .container {
            background-color: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
            text-align: center;
            max-width: 400px;
            width: 90%;
            animation: fadeIn 0.6s ease;
        }

        h2 {
            color: #0077b6;
            margin-bottom: 20px;
            font-size: 24px;
        }

        .loader {
            border: 6px solid #caf0f8;
            border-top: 6px solid #0077b6;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            margin: 20px auto;
            animation: spin 1s linear infinite;
        }

        a {
            display: inline-block;
            margin-top: 25px;
            background: #00b4d8;
            color: white;
            padding: 12px 28px;
            border-radius: 30px;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s ease;
        }

        a:hover {
            background: #0096c7;
            transform: scale(1.05);
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>⏳ Your Order is Being Prepared</h2>
        <div class="loader"></div>
        <a href="order_ready.php">➡ Go to Order Ready Page</a>
    </div>
</body>
</html>