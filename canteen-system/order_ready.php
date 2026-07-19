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
    <title>Order Ready</title>
    <style>
        body {
            background: linear-gradient(135deg, #caf0f8, #edf6f9);
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            overflow: hidden;
        }

        .box {
            background: #ffffff;
            padding: 50px;
            border-radius: 25px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
            text-align: center;
            animation: fadeIn 1s ease-in-out;
        }

        h2 {
            color: #0077b6;
            font-size: 24px;
            margin-bottom: 25px;
        }

        a {
            background: #00b4d8;
            color: white;
            padding: 12px 30px;
            border-radius: 30px;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s ease;
            display: inline-block;
        }

        a:hover {
            background: #0096c7;
            transform: scale(1.05);
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>
    <div class="box">
        <h2>✅ Your Order is Ready!<br> Please Collect It</h2>
        <a href="feedback.php">Give Feedback</a>
    </div>
</body>
</html>