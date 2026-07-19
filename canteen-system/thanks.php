<!DOCTYPE html>
<html>
<head>
    <title>Thank You!</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #d0f0ff, #f3fcff);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .thankyou-box {
            text-align: center;
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
            max-width: 500px;
            animation: fadeIn 1.2s ease;
        }

        .thankyou-box h1 {
            font-size: 36px;
            color: #0077b6;
            margin-bottom: 10px;
        }

        .thankyou-box p {
            font-size: 18px;
            color: #555;
            margin-top: 10px;
        }

        .thankyou-box a {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 25px;
            background-color: #00b4d8;
            color: white;
            text-decoration: none;
            border-radius: 30px;
            transition: background-color 0.3s ease;
        }

        .thankyou-box a:hover {
            background-color: #0077b6;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>

    <div class="thankyou-box">
        <h1>Thank You!</h1>
        <p>Your order is complete and we appreciate your feedback.</p>
        <a href="menu.php">Back to Menu</a>
    </div>

</body>
</html>

